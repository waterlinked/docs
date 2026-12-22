# DVL A100/A250 changelog

This page applies to DVL A100 and DVL A250.

See [Software updates](https://docs.waterlinked.com/dvl/sw-update/index.md) for more information on software updates.

## 3.6.0 (2026-11-17)

- Improve range for A100/A250
- Improve tank/pool performance
- Fix issue with protocol rejecting water tracking mode (Serial and JSON)
- Fix issue with stored settings sometimes being reset when changing another configuration in the UI
- PD0 protocol support (experimental)

## 3.5.2 (2026-09-29)

- Disable serial output by default
- Add output protocol configuration
- Add option to configure range mode
- Improve diagnostic log dialog
- Improve charts and plotting
- Improve dashboard layout and eligibility on smaller screens
- Improve dead-reckoning positioning

## 3.4.0 (2026-07-02)

- Add support for A100
- Add periodic cycling configuration in the GUI (already configurable through the API)
- Accessibility improvement (WCAG2 Compliant)
- Improve dead-reckoning positioning

## 3.3.0 (2026-06-18)

- Add water tracking
- Add `get_version_info` command to the TCP JSON API
- Improve dead-reckoning positioning
- Add time API over TCP JSON API and serial, see [Time](https://docs.waterlinked.com/dvl/time/index.md)

## 3.2.0 (2026-03)

- Initial public release
