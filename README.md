# W-DN-17002 User Manuals

[![Deploy Water Linked Docs](https://github.com/waterlinked/waterlinked.github.io/actions/workflows/build.yml/badge.svg)](https://github.com/waterlinked/waterlinked.github.io/actions/workflows/build.yml)

We are using mkdocs to manage our documentation.

# Contributing

We're really happy if you want to contribute to make the documentation better!
This is done by creating a pull request.

1. Download and install dependencies

Install [uv](https://docs.astral.sh/uv/getting-started/installation/). It will
install the required Python version and manage the virtual environment.

```sh
git clone https://github.com/waterlinked/docs.git
cd docs

uv sync --locked

./install-hooks.sh  # (Optional) To automatically check links on git push
```

2. Make changes using your favorite editor

3. Test them

```sh
uv run mkdocs serve  # Allow you to view the changes in your browser
```
* Fire up your browser and go to localhost:8000

Always start the tools with `uv run`. It installs what `uv.lock` lists before it starts the
tool, so a new plugin or version never has to be installed by hand. If you use
[direnv](https://direnv.net), the `.envrc` file does the same when you enter the folder, and
plain `mkdocs serve` works. Run `direnv allow` once to accept the file.

> **Note:** `mkdocs serve` and `mkdocs build` do *not* generate the PDF manuals, because that
> takes a few minutes and needs Chromium. The "Download PDF" buttons therefore point to files
> that do not exist until you have built them once. To build and serve the complete site,
> website plus PDFs, run:
>
> ```sh
> scripts/build_site.sh --serve
> ```
>
> See [PDF manuals](#pdf-manuals) for the details and for reviewing the PDFs of a pull request.

Verify links are valid:

```sh
./check-links.sh
```
This also checks that all images resolve. Images written as raw HTML (`<img src="...">`) are not
checked by mkdocs, so they are verified against the built site by `check-images.py`. Note that such
paths are relative to the *page URL*, not to the markdown file: a page `docs/dvl/foo.md` is served
as `/dvl/foo/`, so an image in `docs/img/` is reached with `../../img/`. To run the check alone:

```sh
uv run mkdocs build -d /tmp/site && uv run python check-images.py /tmp/site
```

## PDF manuals

Every product (each top-level section in the `nav` of `mkdocs.yml`) is also published as a PDF
manual. Each page on the website has a "Download PDF" button for its product, and the home page
lists all manuals.

The PDFs are generated from the built website by `scripts/build_pdf.py`, so they always contain
the same pages and content. Page order and grouping follow the `nav`: when you add, remove or
move a page in the `nav`, the PDF changes with it. Nothing has to be updated by hand.

The build fails if a page from the `nav` is missing in its PDF, if an internal link is broken,
or if an image is missing.

### Building the complete site locally

The normal `mkdocs serve` / `mkdocs build` only builds the website. The PDFs are a separate,
slower step, so that editing pages stays fast and contributors who only fix text do not need
Chromium. To build everything in one go (website, PDFs, website again so it serves the PDFs
under `/pdf/`):

```sh
scripts/build_site.sh            # full build into site/ and docs/pdf/
scripts/build_site.sh --serve    # same, then serves it on http://localhost:8000
```

The first run downloads Chromium for Playwright (about 115 MB, once). The PDFs are written to
`docs/pdf/`, which is ignored by git, and every later `mkdocs serve` or `mkdocs build` includes
them until you delete that folder.

To run the PDF step on its own:

```sh
uv run playwright install chromium   # once
uv run python scripts/build_pdf.py
uv run python scripts/build_pdf.py --only "Underwater GPS"   # just one product
```

### Reviewing the PDFs of a pull request

The PDFs are part of the review. Two ways to get them:

* **Without building anything:** after a push, GitHub Actions builds the PDFs for every branch.
  Open the workflow run of the branch (Actions tab), download the `pdf-manuals` artifact and
  open the PDFs.
* **Locally:** check out the branch and run `scripts/build_site.sh --serve`, then use the
  "Download PDF" buttons or open `docs/pdf/` directly.

Things to look at: the cover (logo, product name, date), the table of contents against the `nav`,
page breaks around tables and images, and that every page of the section is present. The build
itself fails if a nav page is missing from a PDF, an internal link is broken or an image is
missing. On `master` the PDFs are published with the website under `/pdf/`.

Styling of the PDFs is in `scripts/pdf/pdf.css`, the button is in
`overrides/partials/pdf-download.html`.


## llms.txt for AI tools

AI tools read the documentation as text, not as a web page. The build therefore also publishes:

| File | Content |
| --- | --- |
| `/llms.txt` | Index of all pages, with a short description of each page |
| `<page URL>/index.md` | One page as markdown |
| `/llms-full.txt` | All pages in one markdown file |
| `/llms-full-<product>.txt` | All pages of one product, for example `/llms-full-dvl.txt` |

The `mkdocs-llmstxt` plugin writes `llms.txt` and the page files. `scripts/llms_txt.py` writes
the `llms-full` files and cleans the pages before they are converted to markdown. It keeps the
alt text of images, the text labels of inline SVG diagrams and the labels of tabs. An image with
alt text that is empty, `Pixels` or a file name is left out, so a good alt text is the only part
of an image that an AI tool sees.

When you add, remove or move a page in the `nav`, update the matching section under
`plugins: llmstxt` in `mkdocs.yml` as well. The strict build fails when the two differ.

The description of a page in `llms.txt` is also its meta description for search engines. It is
taken from, in this order:

1. The text after the page under `plugins: llmstxt` in `mkdocs.yml` (`llms.txt` only).
2. `description:` in the front matter of the page.
3. The first paragraph of the page.

So start a page with one or two sentences that say what the page covers and which models it
applies to.

## Deploy changes to server
After the changes have been tested and they work, push the changes to a branch, and make a merge request. The documentation site will built automatically and links will be verified.

Once the pull request is merged the documentation will be automatically built and published to https://docs.waterlinked.com.

The site is published with GitHub Pages directly from the workflow run (`.github/workflows/build.yml`). It is not stored in a `gh-pages` branch. The custom domain is set in the repository settings under Pages.
