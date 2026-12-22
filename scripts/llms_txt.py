"""Plain-text output of the documentation for AI tools (llms.txt, see https://llmstxt.org).

The mkdocs-llmstxt plugin writes /llms.txt (an index of all pages) and one markdown file per page
(<page URL>/index.md). This file adds what the plugin does not do. mkdocs.yml uses it twice:

As a MkDocs hook (`hooks:`), it
  * fails the strict build when the page list of the plugin and the `nav` differ,
  * gives every page a meta description, taken from its first paragraph unless the page sets
    `description:` in its front matter,
  * adds these descriptions to /llms.txt,
  * writes /llms-full.txt (all pages) and /llms-full-<product>.txt (one product).

As the `preprocess` module of the plugin, it cleans the HTML of a page before the plugin converts
it to markdown. The plugin's own cleaning (`autoclean`) removes every image, inline SVG and tab
label. Here the alt text of an image, the text labels of an SVG and the tab labels are kept, since
they often say which model or revision the content applies to.
"""

from __future__ import annotations

import fnmatch
import html
import logging
import re
from pathlib import Path
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from mkdocs.plugins import event_priority

log = logging.getLogger("mkdocs.hooks.llms_txt")

PLUGIN = "llmstxt"
MIN_DESCRIPTION = 40
MAX_DESCRIPTION = 200

_files = None                        # mkdocs Files of the current build
_descriptions: dict[str, str] = {}   # page source path -> description


# --------------------------------------------------------------------------------------------
# MkDocs hook
# --------------------------------------------------------------------------------------------

def _sections(config) -> dict[str, dict[str, str]]:
    """The sections of the llmstxt plugin: {section title: {page source path: description}}."""
    plugin = config.plugins.get(PLUGIN)
    if plugin is None:
        return {}
    all_pages = [f.src_uri for f in _files.documentation_pages()] if _files else []
    sections: dict[str, dict[str, str]] = {}
    for title, items in plugin.config.sections.items():
        pages: dict[str, str] = {}
        for item in items:
            path, description = next(iter(item.items())) if isinstance(item, dict) else (item, "")
            for match in (fnmatch.filter(all_pages, path) if "*" in path else [path]):
                pages[match] = description or ""
        sections[title] = pages
    return sections


def _slug(title: str) -> str:
    """Same rule as pdf_slug() in scripts/build_pdf.py, so the file names match the PDF names."""
    return title.lower().replace("/", "").replace(" ", "-")


def on_files(files, config):
    global _files
    _files = files
    _descriptions.clear()
    return files


def on_nav(nav, config, files):
    """Warn (an error in a strict build) when the plugin's page list and the nav differ."""
    sections = _sections(config)
    if not sections:
        return nav
    in_nav = {page.file.src_uri for page in nav.pages} - {"index.md"}
    listed = {path for pages in sections.values() for path in pages}
    for path in sorted(in_nav - listed):
        log.warning(f"'{path}' is in the nav but not in 'plugins: llmstxt: sections' in mkdocs.yml. "
                    "Add it there, or it is left out of llms.txt.")
    for path in sorted(listed - in_nav):
        log.warning(f"'{path}' is in 'plugins: llmstxt: sections' in mkdocs.yml but not in the nav. "
                    "Remove it there.")
    return nav


def _describe(markdown: str) -> str:
    """The first paragraph of plain text on the page, as one line of at most MAX_DESCRIPTION.

    Returns "" when the page has no such paragraph before its first table, or only a very short
    one. The page then gets the description of the site.
    """
    paragraph: list[str] = []
    in_code = in_html = False
    for line in markdown.splitlines():
        text = line.strip()
        if text.startswith(("```", "~~~")):
            in_code = not in_code
            continue
        if in_code:
            continue
        if re.match(r"<(svg|div|table|details|iframe)\b", text):
            in_html = not re.search(r"</(svg|div|table|details|iframe)>\s*(<br>)?$", text)
            continue
        if in_html:
            in_html = not re.search(r"</(svg|div|table|details|iframe)>", text)
            continue
        if text.startswith("|") and not paragraph:   # text after the first table is not an intro
            break
        skip = (not text or line.startswith(("    ", "\t"))
                or text.startswith(("#", "!", "|", "<", "\\", "===", "???", "---", "***", "[^", "{",
                                    "*[", "Applies to:"))
                or re.fullmatch(r"\[[^\]]*\]\([^)]*\)[.!]?", text) is not None)  # a line that is only a link
        if skip:
            if paragraph:
                break
            continue
        if re.match(r"([*+-]|\d+\.)\s", text):   # a list is not a description
            if paragraph:
                break
            continue
        paragraph.append(text)
    text = " ".join(paragraph)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)            # images
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)        # links: keep the link text
    text = re.sub(r"\{[^}]*\}", "", text)                       # attribute lists
    text = re.sub(r"<[^>]+>", "", text)                         # inline HTML
    text = re.sub(r"[*_`]", "", text)
    text = html.unescape(re.sub(r"\s+", " ", text)).strip()
    if len(text) < MIN_DESCRIPTION:
        return ""
    if text.endswith(":") and ". " in text:   # "... . It lets us:" introduces a list, drop that part
        text = text[:text.rfind(". ") + 1]
    if len(text) <= MAX_DESCRIPTION:
        return text
    cut = text[:MAX_DESCRIPTION]
    end = max(cut.rfind(". "), cut.rfind("? "), cut.rfind("! "))
    if end > 60:
        return cut[:end + 1]
    return cut[:cut.rfind(" ")].rstrip(",;:") + "..."


def on_page_markdown(markdown, page, config, files):
    if not page.meta.get("description") and not page.is_homepage:
        description = _describe(markdown)
        if description:
            page.meta["description"] = description
    _descriptions[page.file.src_uri] = str(page.meta.get("description") or "")
    return markdown


@event_priority(-100)   # after the llmstxt plugin has written llms.txt and the page markdown files
def on_post_build(config):
    sections = _sections(config)
    if not sections or _files is None:
        return
    plugin = config.plugins[PLUGIN]
    site_dir = Path(config.site_dir)
    site_url = config.site_url if config.site_url.endswith("/") else config.site_url + "/"

    intro = ""
    if config.site_description:
        intro += f"> {config.site_description}\n\n"
    if plugin.config.markdown_description:
        intro += f"{plugin.config.markdown_description.strip()}\n\n"
    intro += f"Index of all pages: {site_url}llms.txt\n"

    md_url_description: dict[str, str] = {}
    all_parts: list[str] = []
    full_files: list[tuple[str, str, int]] = []   # (title, file name, size in kB)
    for title, pages in sections.items():
        parts: list[str] = []
        for path in pages:
            file = _files.get_file_from_path(path)
            if file is None:
                continue
            md_path = Path(file.abs_dest_path).with_suffix(".md")
            if not md_path.is_file():
                continue
            md_url = urljoin(site_url, Path(file.dest_uri).with_suffix(".md").as_posix())
            md_url_description[md_url] = _descriptions.get(path, "")
            page_url = urljoin(site_url, file.url)
            content = md_path.read_text(encoding="utf8").strip()
            parts.append(f"---\n\nProduct: {title}\nPage: {page_url}\n\n{content}\n")
        if not parts:
            continue
        name = f"llms-full-{_slug(title)}.txt"
        text = f"# {config.site_name}: {title}\n\n{intro}\n" + "\n".join(parts)
        (site_dir / name).write_text(text, encoding="utf8")
        full_files.append((title, name, round(len(text.encode("utf8")) / 1000)))
        all_parts.extend(parts)

    text = f"# {config.site_name}\n\n{intro}\n" + "\n".join(all_parts)
    (site_dir / "llms-full.txt").write_text(text, encoding="utf8")
    total = round(len(text.encode("utf8")) / 1000)

    # llms.txt: add the page description to every entry that has none in mkdocs.yml, then list
    # the llms-full files.
    index_path = site_dir / "llms.txt"
    lines = []
    for line in index_path.read_text(encoding="utf8").splitlines():
        entry = re.fullmatch(r"- \[(.+)\]\((\S+)\)", line)
        if entry and md_url_description.get(entry.group(2)):
            line += f": {md_url_description[entry.group(2)]}"
        lines.append(line)
    lines += ["## Complete documentation as one file", "",
              f"- [All products]({site_url}llms-full.txt): every page listed above in one markdown file, {total} kB"]
    lines += [f"- [{title}]({site_url}{name}): all {title} pages in one markdown file, {size} kB"
              for title, name, size in full_files]
    index_path.write_text("\n".join(lines) + "\n", encoding="utf8")


# --------------------------------------------------------------------------------------------
# `preprocess` module of the mkdocs-llmstxt plugin
# --------------------------------------------------------------------------------------------

# Alt texts that say nothing about the image.
_EMPTY_ALT = {"", "pixels", "image", "img", "picture", "screenshot", "photo"}


def _useful_alt(img) -> str:
    alt = " ".join(str(img.get("alt") or "").split())
    if alt.lower() in _EMPTY_ALT:
        return ""
    if " " not in alt and re.search(r"[_\-.]|\d", alt):   # a file name, not a description
        return ""
    return alt


def _paragraph(soup, text: str, tag: str):
    p = soup.new_tag("p")
    inner = soup.new_tag(tag)
    inner.string = text
    p.append(inner)
    return p


def preprocess(soup: BeautifulSoup, output: str) -> None:
    """Called by the llmstxt plugin with the HTML of one page, before conversion to markdown."""
    for element in soup.select("a.headerlink, .twemoji"):
        element.decompose()

    # Tabs: write the label of each tab above its content.
    for tab_set in soup.select(".tabbed-set"):
        labels_box = tab_set.find(class_="tabbed-labels", recursive=False)
        content = tab_set.find(class_="tabbed-content", recursive=False)
        if labels_box is None or content is None:
            continue
        labels = [label.get_text(" ", strip=True) for label in labels_box.find_all("label")]
        blocks = content.find_all(class_="tabbed-block", recursive=False)
        for label, block in zip(labels, blocks):
            block.insert(0, _paragraph(soup, label, "strong"))
        labels_box.decompose()
        for radio in tab_set.find_all("input", recursive=False):
            radio.decompose()

    # Notes and warnings: make the title bold, so "Warning" does not read as body text.
    for title in soup.select("p.admonition-title, details > summary"):
        title.replace_with(_paragraph(soup, title.get_text(" ", strip=True), "strong"))

    # Images: keep the alt text when it describes the image.
    for img in soup.find_all("img"):
        alt = _useful_alt(img)
        if alt:
            note = soup.new_tag("em")
            note.string = f"Image: {alt}"
            img.replace_with(note)
            continue
        parent = img.parent
        img.decompose()
        if parent is not None and parent.name == "a" and not parent.get_text(strip=True) and parent.find(True) is None:
            parent.decompose()

    # Inline SVG diagrams: keep their text labels.
    for svg in soup.find_all("svg"):
        labels: list[str] = []
        for node in svg.find_all(["title", "desc", "text"]):
            label = node.get_text(" ", strip=True)
            if label and label not in labels:
                labels.append(label)
        if labels:
            svg.replace_with(_paragraph(soup, "Diagram with the labels: " + "; ".join(labels), "em"))
        else:
            svg.decompose()

    # Code blocks with line numbers: keep the code only.
    for table in soup.find_all("table", attrs={"class": "highlighttable"}):
        code = table.find("code")
        if code is not None:
            table.replace_with(BeautifulSoup(f"<pre>{html.escape(code.get_text())}</pre>", "html.parser"))
