# DVL A50/A125 web GUI

This page applies to DVL A50 and DVL A125.

The DVL A50/A125 web GUI can be used to check live status, configure settings, select outputs, collect diagnostic logs, and view software and device information.

## Open the web GUI

1. Connect power and Ethernet to the DVL.
1. Make sure the DVL is submerged before normal operation.
1. Open a web browser and go to the DVL address.
1. See [Network Setup](https://docs.waterlinked.com/dvl/networking/index.md) if the web GUI does not open.

## Demo GUI

Use the public [DVL A50/A125 demo GUI](https://dvl.demo.waterlinked.com/#/) to explore the interface without connecting to a DVL.

The demo runs on simulated data. It does not replace testing with your own DVL in water. Hardware status, bottom lock, acoustic conditions, and output integrations must still be verified on the real installation.

## Dashboard

Use the dashboard to view the current DVL status, velocity data, bottom lock state, altitude, dead-reckoning information, and other live information.

Open the public [dashboard demo page](https://dvl.demo.waterlinked.com/#/).

### Verify bottom lock

1. Confirm that the DVL is submerged and the transducers have a clear line of sight to the bottom.
1. Open the dashboard.
1. Check that acoustics are enabled.
1. Check that velocity is valid.
1. Check that altitude is stable and reasonable for the test environment.
1. Check the figure of merit (FOM) or uncertainty indicator if shown.

**Note**

Figure of merit is a confidence indicator for the velocity estimate. A high value means the velocity measurement is less certain.

If velocity is invalid or bottom lock is unreliable, see [How to diagnose](https://docs.waterlinked.com/dvl/how-to-diagnose/index.md).

### View velocity and navigation

1. Open the dashboard.
1. Check that velocity is valid before using the values.
1. Review speed, altitude, ping rate, and FOM.
1. Use the horizontal and vertical velocity views to confirm the movement direction.
1. Use the map view only after checking the dead reckoning limitations.

See [Dead reckoning](https://docs.waterlinked.com/dvl/dead-reckoning/index.md) for the reference frame and limitations.

**Warning**

Dead reckoning will drift over time. Do not use the map view as an absolute position reference unless your system also provides an external position reference.

## Outputs

Use the outputs page to configure which data outputs are enabled and how data is sent from the DVL.

Open the public [outputs demo page](https://dvl.demo.waterlinked.com/#/outputs).

1. Open the outputs page.
1. Select the output protocol required by your integration.
1. Configure serial settings if you use the UART interface.
1. Save the configuration.
1. Reconnect or restart the receiving system if required by the integration.

See [Settings and configuration](https://docs.waterlinked.com/dvl/configuration/#output-settings), [Integration](https://docs.waterlinked.com/dvl/integration/index.md), [DVL A50/A125 TCP JSON API](https://docs.waterlinked.com/dvl/dvl-json-protocol/index.md), and [DVL A50/A125 serial protocol](https://docs.waterlinked.com/dvl/dvl-serial-protocol/index.md).

## Configuration

Use the configuration page to change DVL settings such as speed of sound, range mode, mounting rotation, water tracking, network settings, and maintenance actions.

Open the public [configuration demo page](https://dvl.demo.waterlinked.com/#/config).

See [Settings and configuration](https://docs.waterlinked.com/dvl/configuration/index.md), [Axes](https://docs.waterlinked.com/dvl/axes/index.md), [Range mode](https://docs.waterlinked.com/dvl/range-mode/index.md), and [Water tracking](https://docs.waterlinked.com/dvl/water-tracking/index.md).

## Diagnostics

Use the diagnostics page to view live diagnostic information while the DVL is operating. This can help you see whether status, signal quality, transducer distances, or validity changes when the vehicle moves, thrusters run, or the environment changes.

Open the public [diagnostics demo page](https://dvl.demo.waterlinked.com/#/diagnostic).

See [How to diagnose](https://docs.waterlinked.com/dvl/how-to-diagnose/index.md) for symptom-based checks.

## Diagnostic log

The DVL A50/A125 web GUI has a separate diagnostic log page.

Use the diagnostic log page to collect a diagnostic log when troubleshooting or when requested by Water Linked support.

Open the public [diagnostic log demo page](https://dvl.demo.waterlinked.com/#/collect).

See [Diagnostic log](https://docs.waterlinked.com/dvl/diagnostic-log/index.md) for collection guidance and the [support package checklist](https://docs.waterlinked.com/dvl/support-package-checklist/index.md) before contacting Water Linked support.

## About

Use the About page to view software version, chip ID, product information, release notes, and software update actions if available.

Open the public [About demo page](https://dvl.demo.waterlinked.com/#/about).

Software updates are covered in [Software updates](https://docs.waterlinked.com/dvl/sw-update/index.md).
