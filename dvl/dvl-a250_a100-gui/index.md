# DVL A100/A250 web GUI

This page applies to DVL A100 and DVL A250.

The DVL A100/A250 web GUI can be used to check live status, configure settings, view diagnostics, collect diagnostic logs, and view software and device information.

## Open the web GUI

1. Connect power and Ethernet to the DVL.
1. Make sure the DVL is submerged before normal operation.
1. Open a web browser and go to the DVL address:
   - `http://waterlinked-dvl` when mDNS is available.
   - `http://192.168.194.95` when using the fallback IP.
1. See [Network Setup](https://docs.waterlinked.com/dvl/networking/index.md) if the web GUI does not open.

## Demo GUI

Use the public [DVL A100/A250 demo GUI](https://dvl2.demo.waterlinked.com/) to explore the interface without connecting to a DVL.

The demo runs on simulated data. It does not replace testing with your own DVL in water. Hardware status, bottom lock, acoustic conditions, and output integrations must still be verified on the real installation.

## Dashboard

Use the dashboard to view the current DVL status, velocity data, bottom lock state, dead-reckoning information, and other live information.

Open the public [dashboard demo page](https://dvl2.demo.waterlinked.com/).

### Verify bottom lock

1. Confirm that the DVL is submerged and the transducers have a clear line of sight to the bottom.
1. Open the dashboard.
1. Check that acoustics are enabled.
1. Check that velocity is valid.
1. Check that altitude and transducer distances are stable and reasonable for the test environment.
1. If you use the data stream for integration, compare the web GUI status with the TCP JSON API or serial output.

**Note**

A DVL can be connected and healthy without having bottom lock. Bottom lock also depends on altitude, bottom conditions, acoustic noise, range mode, and vehicle motion.

If velocity is invalid or bottom lock is unreliable, see [How to diagnose](https://docs.waterlinked.com/dvl/how-to-diagnose/index.md).

### View velocity and navigation

1. Open the dashboard.
1. Check that velocity is valid before using the values.
1. Review horizontal velocity, vertical velocity, altitude, and transducer validity.
1. Use figure of merit or uncertainty indicators as a confidence check when they are available.
1. Use the local map/dead-reckoning view only after checking the dead reckoning limitations.

See [Dead reckoning](https://docs.waterlinked.com/dvl/dead-reckoning/index.md) for the reference frame and limitations. The [DVL versions without dead reckoning](https://docs.waterlinked.com/dvl/dead-reckoning/#dvl-versions-without-dead-reckoning), such as the DVL A100 and DVL A250 4,000 m versions, do not provide orientation or dead reckoning.

**Warning**

Dead reckoning will drift over time. Do not use the map view as an absolute position reference unless your system also provides an external position reference.

## Configuration

Use the configuration page to change DVL settings such as speed of sound, range mode, mounting rotation, water tracking, network settings, and maintenance actions.

Open the public [configuration demo page](https://dvl2.demo.waterlinked.com/#config).

See [Settings and configuration](https://docs.waterlinked.com/dvl/configuration/index.md), [Axes](https://docs.waterlinked.com/dvl/axes/index.md), [Range mode](https://docs.waterlinked.com/dvl/range-mode/index.md), and [Water tracking](https://docs.waterlinked.com/dvl/water-tracking/index.md).

Gyro calibration is not available yet on DVL A100/A250. It will be added in a future software release.

## Diagnostics and diagnostic log

Use the diagnostics page to view live diagnostic information and collect a diagnostic log when troubleshooting or when requested by Water Linked support.

Open the public [diagnostics demo page](https://dvl2.demo.waterlinked.com/#diagnostics).

See [Diagnostic log](https://docs.waterlinked.com/dvl/diagnostic-log/index.md) for collection guidance, [How to diagnose](https://docs.waterlinked.com/dvl/how-to-diagnose/index.md) for symptom-based checks, and the [support package checklist](https://docs.waterlinked.com/dvl/support-package-checklist/index.md) when preparing a support request.

## About

Use the About page to view software version, chip ID, product information, and software update actions if available.

Open the public [About demo page](https://dvl2.demo.waterlinked.com/#about).

Software updates are covered in [Software updates](https://docs.waterlinked.com/dvl/sw-update/index.md).
