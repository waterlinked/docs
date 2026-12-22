# Settings and configuration

Use settings when the DVL installation, operating environment, or integration interface changes. Avoid changing settings during an operation unless you understand how the change affects velocity output, bottom lock, and dead reckoning.

## Open settings

Open the DVL web GUI and go to the settings or configuration page for your model family:

- DVL A50/A125: [preview the configuration interface on the demo site](https://dvl.demo.waterlinked.com/#/config)
- DVL A100/A250: [preview the configuration interface on the demo site](https://dvl2.demo.waterlinked.com/#config)

Configuration can also be performed by protocol:

- [DVL A50/A125 TCP JSON API configuration](https://docs.waterlinked.com/dvl/dvl-json-protocol/#configuration-over-json)
- [DVL A50/A125 serial configuration](https://docs.waterlinked.com/dvl/dvl-serial-protocol/#configuration-over-serial)
- [DVL A100/A250 TCP JSON API configuration](https://docs.waterlinked.com/dvl/dvl-a250_a100-json-protocol/#configuration-over-json)
- [DVL A100/A250 serial configuration](https://docs.waterlinked.com/dvl/dvl-a250_a100-serial-protocol/#configuration-over-serial)

For DVL A50/A125, output protocol settings are also available in a separate [preview of the output configuration on the demo site](https://dvl.demo.waterlinked.com/#/outputs).

## Settings are saved

All settings are stored in the DVL and kept across reboots and power cycles. They are also carried over when the DVL is updated to a newer software version. Only a [factory reset](#network-and-maintenance) clears them.

**Check settings after a software update**

After updating to a newer software version, open the configuration page and check that the settings are still as expected. The settings are designed to carry over, but a check takes a minute and confirms nothing was lost in the update.

## Operating configurations

| Setting                  | Use                                                                                                                                                                                                     |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Speed of sound           | Set the speed of sound for the water conditions.                                                                                                                                                        |
| Mounting rotation offset | Align DVL output with the vehicle frame. See [Axes](https://docs.waterlinked.com/dvl/axes/index.md).                                                                                                    |
| Acoustic enabled         | Enable or disable acoustic pinging.                                                                                                                                                                     |
| Dark mode                | Disable the LED to avoid interference with cameras.                                                                                                                                                     |
| Range mode               | Limit the altitude range used when searching for bottom lock. See [Range mode](https://docs.waterlinked.com/dvl/range-mode/index.md).                                                                   |
| Periodic cycling         | Periodically validate that the DVL is locked to the real bottom. See [Periodic cycling](#periodic-cycling).                                                                                             |
| Water tracking           | Use velocity relative to the water column instead of the bottom. See [Water tracking](https://docs.waterlinked.com/dvl/water-tracking/index.md).                                                        |
| Hardware trigger         | Activate [hardware triggering](https://docs.waterlinked.com/dvl/dvl-triggering/#hardware-triggering). Disabled by default; trigger pulses on the RX line are ignored until enabled. Only for A100/A250. |

**Warning**

Incorrect speed of sound, mounting rotation, range mode, tracking mode, or output protocol settings can cause the DVL data to appear incorrect, even when the hardware is functioning properly.

## Periodic cycling

Periodic cycling is available on all DVL models.

When periodic cycling is enabled, the DVL checks every 10 seconds that the bottom it has locked onto is the actual bottom. The check verifies whether there are closer reflections that should be treated as the real bottom.

Periodic cycling is enabled by default. It is useful in reflective environments with many multipath reflections, such as tanks or pools.

The drawback is that some measurements are lost during the validation check. If you operate in open water with stable bottom conditions and need as many measurements as possible, consider turning periodic cycling off. If multipath or reflections are a concern, keeping periodic cycling on can improve bottom validation.

To change periodic cycling:

1. Open the settings or configuration page for your DVL model.
1. Find the periodic cycling setting.
1. Turn it on or off for the operating environment.
1. Save the configuration.

You can also configure periodic cycling with the `periodic_cycling_enabled` parameter over the TCP JSON API or serial protocol.

## Output settings

Use output settings when an external system needs a specific serial protocol, TCP JSON API, or PD format.

1. Choose the protocol required by the receiving system.
1. Configure serial settings if the integration uses the serial interface.
1. Save the configuration.
1. Reconnect or restart the receiving system if required by the integration.

The serial output protocol setting also enables or disables the serial output. It is disabled by default on DVL A100/A250 and enabled by default on DVL A50/A125. The setting is available in the web GUI and over the serial protocol with the `wcp` command, but not over the TCP JSON API. Disabling the serial output stops only the report stream; serial commands, and hardware triggering on DVL A100/A250, keep working. See [Integration](https://docs.waterlinked.com/dvl/integration/#serial-output-is-disabled-by-default-on-dvl-a100a250).

Electrical interfaces differ by model:

- DVL A50 and DVL A125 use a 3.3 V UART interface that is 5 V tolerant.
- DVL A100 and DVL A250 use RS232.

See [DVL electrical connection](https://docs.waterlinked.com/dvl/electrical/#terminal-serial-interface) and [Integration](https://docs.waterlinked.com/dvl/integration/index.md) before connecting external equipment.

## Commands

Actions that can be performed on the DVL.

| Command              | Use                                                                                                                                                       |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Reset dead reckoning | Reset the origin and attitude from the current DVL position and attitude. See [Dead reckoning](https://docs.waterlinked.com/dvl/dead-reckoning/index.md). |
| Calibrate gyro       | Calibrate the gyro. Only for A50/A125.                                                                                                                    |
| Trigger ping         | Tell the DVL to send a single ping. This has more latency than hardware triggering.                                                                       |

## Network and maintenance

| Setting                   | Use                                                                                                         |
| ------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Network configuration     | Use DHCP or a static IP address. See [Network Setup](https://docs.waterlinked.com/dvl/networking/index.md). |
| System time configuration | Configure NTP or set time manually.                                                                         |
| Factory reset             | Reset all configuration. Reboot is required.                                                                |
| Reboot                    | Restart the DVL.                                                                                            |
