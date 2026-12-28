# FAQ

This FAQ applies to DVL A50, DVL A100, DVL A125, and DVL A250 unless a question states otherwise.

## 1. How do I access the web GUI?

Applies to: all DVL models

Connect power and Ethernet, then open the DVL address in a web browser. Ethernet is recommended for first setup because it gives access to the web GUI, diagnostics, configuration, software updates, and the TCP data stream.

See [Network setup](https://docs.waterlinked.com/dvl/networking/index.md) for mDNS, fallback IP, direct Ethernet connection, and TCP data stream information.

______________________________________________________________________

## 2. What should I check if I cannot connect to the web GUI?

Applies to: all DVL models

Check:

- Power and LED status.
- Ethernet cable and connector condition.
- Computer network configuration.
- Whether mDNS is available on the network.
- The fallback IP address if mDNS does not resolve.
- Whether the DVL is in thermal shutdown.

See [Network setup](https://docs.waterlinked.com/dvl/networking/index.md), [DVL electrical connection](https://docs.waterlinked.com/dvl/electrical/index.md), and [How to diagnose](https://docs.waterlinked.com/dvl/how-to-diagnose/index.md).

______________________________________________________________________

## 3. Why does the DVL lose connection?

Applies to: all DVL models

When the DVL disconnects or drops out during operation, the common causes are insufficient power, poor cable or connector contact, thermal shutdown, and network configuration issues.

Check [Network setup](https://docs.waterlinked.com/dvl/networking/index.md), [DVL electrical connection](https://docs.waterlinked.com/dvl/electrical/index.md), and [How to diagnose](https://docs.waterlinked.com/dvl/how-to-diagnose/index.md).

______________________________________________________________________

## 4. Why does the DVL lose bottom lock?

Applies to: all DVL models

Bottom lock depends on altitude, bottom conditions, line of sight, acoustic noise, vehicle motion, and range mode. If bottom lock is lost, check that the bottom is within the selected range, all beams have a clear path, and the DVL is not operating in bubbles or disturbed water.

See [Loss of bottom lock](https://docs.waterlinked.com/dvl/how-to-diagnose/#loss-of-bottom-lock) and [Installation](https://docs.waterlinked.com/dvl/installation/index.md).

______________________________________________________________________

## 5. Why does the DVL velocity become invalid or drop to zero?

Applies to: all DVL models

Velocity can become invalid when the DVL cannot form a valid velocity estimate. Common causes include loss of bottom lock, wrong range mode for the current altitude, blocked beam paths, bubbles, vibration, acoustic interference, or operation outside the conditions where the DVL can track reliably.

See [Invalid velocity](https://docs.waterlinked.com/dvl/how-to-diagnose/#invalid-velocity).

______________________________________________________________________

## 6. How do I download a diagnostic log?

Applies to: all DVL models

Open the web GUI diagnostics or diagnostic log page, put the DVL in the same environment where the issue occurs, enter a short issue description, create the log, and download it.

See [Diagnostic log](https://docs.waterlinked.com/dvl/diagnostic-log/index.md) and [Download diagnostic log](https://docs.waterlinked.com/dvl/how-to-diagnose/#download-diagnostics).

______________________________________________________________________

## 7. What information should I send to Water Linked support?

Applies to: all DVL models

Use the [Support package checklist](https://docs.waterlinked.com/dvl/support-package-checklist/index.md). The most useful items are the diagnostic log, DVL model, serial number if available, software version, failure description, mounting description, installation photos, operating altitude, speed, range mode, tracking mode, environment, active acoustic instruments, and relevant web GUI screenshots.

______________________________________________________________________

## 8. How do I choose range mode?

Applies to: all DVL models

Use automatic range mode unless you know that the DVL should only search within a limited altitude range. If bottom lock is unreliable, make sure the selected range mode includes the actual altitude.

See [Range mode](https://docs.waterlinked.com/dvl/range-mode/index.md).

______________________________________________________________________

## 9. What is periodic cycling?

Applies to: all DVL models

Periodic cycling is a setting that is enabled by default. Every 10 seconds, the DVL checks that the bottom it has locked onto is the actual bottom and that there are no closer reflections that should be treated as the real bottom.

It is useful in reflective environments with many multipath reflections, such as tanks or pools. Some measurements are lost during the validation check. If you operate in open water with stable bottom conditions and need as many measurements as possible, consider turning periodic cycling off.

See [Periodic cycling](https://docs.waterlinked.com/dvl/configuration/#periodic-cycling).

______________________________________________________________________

## 10. What is the difference between bottom tracking and water tracking?

Applies to: all DVL models

Bottom tracking estimates velocity relative to the seabed or another reflecting surface. Water tracking estimates velocity relative to the water column.

Water tracking can be useful when bottom lock is not available or when velocity relative to the water column is required. It should not be treated as bottom-relative velocity.

Water tracking is available on all DVL models, and behaves the same way on all of them.

See [Water tracking](https://docs.waterlinked.com/dvl/water-tracking/index.md).

______________________________________________________________________

## 11. Can air bubbles affect DVL performance?

Applies to: all DVL models

Yes. Air bubbles can scatter or block the acoustic signal and cause weak signal, noisy measurements, invalid velocity, or loss of bottom lock.

Check for bubbles from thrusters, propellers, pumps, hull turbulence, waves, or the DVL moving in and out of the water. See [Air bubbles](https://docs.waterlinked.com/dvl/how-to-diagnose/#air-bubbles) and [Installation](https://docs.waterlinked.com/dvl/installation/#thrusters-propellers-hulls-and-bubbles).

______________________________________________________________________

## 12. Can thrusters or propellers affect DVL performance?

Applies to: all DVL models

Yes. Thrusters, propellers, hull edges, pumps, and other moving water sources can create turbulence and bubbles in the beam paths. Compare DVL performance with thrusters or propellers off and on, and consider moving the DVL away from disturbed flow if performance changes.

See [Thrusters, propellers, and hull turbulence](https://docs.waterlinked.com/dvl/how-to-diagnose/#thrusters-propellers-and-hull-turbulence).

______________________________________________________________________

## 13. Can mechanical vibration affect DVL performance?

Applies to: all DVL models

Yes. Loose brackets, flexible poles, or vibrating mounts can make measurements noisy because the DVL moves relative to the vehicle or boat.

Use a rigid mount and check whether motors, pumps, or thrusters excite the bracket. See [Mechanical vibration and flexible mounts](https://docs.waterlinked.com/dvl/how-to-diagnose/#mechanical-vibration-and-flexible-mounts) and [Rigid mounting and vibration](https://docs.waterlinked.com/dvl/installation/#rigid-mounting-and-vibration).

______________________________________________________________________

## 14. Can the DVL be used on a boat?

Applies to: all DVL models

Yes, but the installation should keep the DVL rigidly mounted, fully submerged, and away from aerated or turbulent flow. Verify bottom lock and velocity at the intended boat speed before relying on the data.

See [Boat-mounted installations](https://docs.waterlinked.com/dvl/how-to-diagnose/#boat-mounted-installations) and [Boat-mounted use](https://docs.waterlinked.com/dvl/installation/#boat-mounted-use).

______________________________________________________________________

## 15. How close to the water surface can the DVL be mounted?

Applies to: all DVL models

The DVL should stay fully submerged during operation. Near the surface, waves, air ingestion, turbulence, and bubbles can affect the acoustic signal. Exact surface-clearance limits depend on the installation and operating conditions.

See [Operation close to the water surface](https://docs.waterlinked.com/dvl/how-to-diagnose/#operation-close-to-the-water-surface) and [Operation close to the surface](https://docs.waterlinked.com/dvl/installation/#operation-close-to-the-surface).

______________________________________________________________________

## 16. Can other acoustic instruments interfere with the DVL?

Applies to: all DVL models

Yes. Other acoustic instruments can interfere if they transmit at overlapping times or create strong acoustic noise in the DVL operating environment.

Test the DVL with the other instruments off, then on. If performance changes, consider physical separation, beam geometry, or trigger/synchronization. See [Active acoustic interference from other sensors](https://docs.waterlinked.com/dvl/how-to-diagnose/#active-acoustic-interference-from-other-sensors) and [Triggering and synchronization](https://docs.waterlinked.com/dvl/integration/#triggering-and-synchronization).

______________________________________________________________________

## 17. Which interface should I use: Ethernet, serial, PD0, PD4, or PD6?

Applies to: all DVL models

Use Ethernet and the web GUI for first setup, diagnostics, configuration, and testing. Use the Water Linked TCP JSON API over Ethernet for custom software integrations. Use the Water Linked serial protocol for direct vehicle integration over the serial interface.

Use PD4 or PD6 only when the receiving system already supports that format. PD0 is available on DVL A100 and DVL A250, but it is still experimental. Contact Water Linked through the [support page](https://waterlinked.com/support) for more information.

See [Integration overview](https://docs.waterlinked.com/dvl/integration/index.md), [PD formats](https://docs.waterlinked.com/dvl/dvl-pd-formats/index.md), [DVL electrical connection](https://docs.waterlinked.com/dvl/electrical/index.md), and the protocol pages for your model.

______________________________________________________________________

## 18. Does the DVL have an RS232 interface?

Applies to: model-specific

DVL A50 and DVL A125 do not use RS232. They use a 3.3 V UART electrical interface that is 5 V tolerant.

DVL A100 and DVL A250 use RS232. The serial output is disabled by default on these models. See [Why do I get no data on the serial port?](#why-do-i-get-no-data-on-the-serial-port).

The serial data protocol is separate from the electrical interface. See [DVL electrical connection](https://docs.waterlinked.com/dvl/electrical/#terminal-serial-interface), [DVL A50/A125 serial protocol](https://docs.waterlinked.com/dvl/dvl-serial-protocol/index.md), and [DVL A100/A250 serial protocol](https://docs.waterlinked.com/dvl/dvl-a250_a100-serial-protocol/index.md).

______________________________________________________________________

## 19. What is the latency when using the API over Ethernet?

Applies to: all DVL models

In our measurements, TCP JSON message latency was typically around 4 ms average, with 2 ms standard deviation and an observed maximum of 13 ms.

This is not a hard real-time guarantee. Actual latency can depend on network setup, host system, load, and integration method.

See [Integration](https://docs.waterlinked.com/dvl/integration/#ethernet-jsontcp), [DVL A50/A125 TCP JSON API](https://docs.waterlinked.com/dvl/dvl-json-protocol/index.md), and [DVL A100/A250 TCP JSON API](https://docs.waterlinked.com/dvl/dvl-a250_a100-json-protocol/index.md).

______________________________________________________________________

## 20. How does triggering and synchronization work?

Applies to: model-specific

Triggering lets an external system control DVL pinging. This can be useful when several acoustic instruments are installed on the same vehicle and should avoid transmitting at the same time.

Triggering and synchronization are handled through the integration interface, not as a web GUI workflow. See [Integration overview](https://docs.waterlinked.com/dvl/integration/#triggering-and-synchronization) and the protocol page for your model.

______________________________________________________________________

## 21. What is the operating range?

Applies to: all DVL models

See [Overview](https://docs.waterlinked.com/dvl/overview/#dvl-comparison) for model comparison and [Range mode](https://docs.waterlinked.com/dvl/range-mode/index.md) for range-mode configuration notes.

______________________________________________________________________

## 22. What is the velocity output frequency?

Applies to: all DVL models

Velocity output frequency varies with altitude and range mode. See [Range mode](https://docs.waterlinked.com/dvl/range-mode/index.md) for the common range-mode concept and model applicability notes.

______________________________________________________________________

## 23. What is the source level or SPL?

Applies to: all DVL models

See the product comparison table in [Overview](https://docs.waterlinked.com/dvl/overview/index.md). The FAQ does not repeat these values so that specifications are maintained in one place.

______________________________________________________________________

## 24. Can I test or operate the DVL in air?

Applies to: all DVL models

You will not get valid velocity measurements in air. It is possible to power the DVL out of water for a short time, but it warms up quickly. If possible, keep the DVL submerged when powered.

A practical lab setup is to keep the DVL submerged in a small bucket of water.

If the DVL must be powered out of water for a short time, disable acoustics in the web GUI to reduce heating.

______________________________________________________________________

## 25. Can the DVL overheat?

Applies to: all DVL models

Yes. The DVL has thermal shutdown to avoid damage. It issues a warning before shutting down at 55℃. Once it cools below 50℃, it automatically restarts. If the overheating issue is not addressed, it may repeat this shutdown/restart cycle.

Keep the DVL in water when powered for normal operation.

______________________________________________________________________

## 26. Do I need to calibrate the IMU each time I power on the DVL?

Applies to: all DVL models

No. The calibration is saved in the DVL and is used until you calibrate again.

The DVL still asks you to calibrate the gyro every time it starts, also after a power cycle. It asks because the temperature may have changed if the DVL has not been used for a long time. If you calibrated recently under similar conditions, a new calibration is probably not necessary. See [Calibration request at every start-up](https://docs.waterlinked.com/dvl/dead-reckoning/#gyro-calibration-at-startup).

______________________________________________________________________

## 27. Will temperature affect the IMU?

Applies to: all DVL models

Yes. The IMU can perform differently under temperatures that differ significantly from the conditions where it was calibrated.

If possible, calibrate the gyro when the DVL has its operating temperature: let the vehicle run in the water first, take it quickly out, calibrate it on a flat surface, and put it back in the water. See [Calibrate the gyro at operating temperature](https://docs.waterlinked.com/dvl/dead-reckoning/#gyro-calibration-temperature).

______________________________________________________________________

## 28. Why does the yaw angle change rapidly?

Applies to: all DVL models

Yaw angle in the web GUI may increase or otherwise change rapidly if the gyro has not been calibrated or if the temperature changes.

See:

- [Dead reckoning](https://docs.waterlinked.com/dvl/dead-reckoning/#starting-dead-reckoning)

**Note**

If only velocity output is required, you can ignore yaw drift. Yaw is only relevant if dead reckoning is used.

______________________________________________________________________

## 29. Can the DVL be used as an ADCP?

Applies to: all DVL models

No. The DVL algorithms are designed to track reflections from the seafloor or another reflecting surface. An ADCP measures reflections from water-borne particles at various depths, which uses a different processing approach.

______________________________________________________________________

## 30. Will the DVL work over a soft seabed, such as sand?

Applies to: all DVL models

Yes, the DVL can operate over soft bottoms. Softer seabeds can absorb more acoustic energy, which may reduce the maximum altitude where the DVL can reliably track. The effect varies by environment and may require testing.

______________________________________________________________________

## 31. How do I update software or firmware?

Applies to: all DVL models

Use the common [Software updates](https://docs.waterlinked.com/dvl/sw-update/index.md) page for all DVL models.

______________________________________________________________________

## 32. Which DVL model should I choose?

Applies to: all DVL models

Choose the DVL model based on required altitude range, platform size, depth rating, velocity range, physical interface, and integration requirements.

See [Overview](https://docs.waterlinked.com/dvl/overview/#dvl-comparison) for the product comparison table and the model pages for mechanical details.

______________________________________________________________________

## 33. How should I maintain the DVL?

Applies to: all DVL models

After operating in seawater, brackish water, chlorinated pools, or any medium other than freshwater, rinse the DVL thoroughly with fresh water to remove residues and salt deposits. Once dry, wipe the exterior with a clean, dry cloth. Avoid solvents or abrasive cleaners.

______________________________________________________________________

## 34. Why do I get no data on the serial port?

Applies to: DVL A100 and DVL A250, and any model where the serial output has been disabled

On DVL A100 and DVL A250 the serial output is disabled by default, so no velocity, transducer, or dead reckoning reports are sent on the RS232 interface until you enable it. On DVL A50 and DVL A125 it is enabled by default but can have been disabled.

Enable the serial output in the web GUI, or send the `wcp` command over serial. The DVL answers serial commands even when the output is disabled, so you can do this from the serial port itself. The setting is not available over the TCP JSON API.

If commands get no reply either, check the wiring, baud rate, and electrical interface for your model. See [DVL electrical connection](https://docs.waterlinked.com/dvl/electrical/#terminal-serial-interface), [DVL A50/A125 serial protocol](https://docs.waterlinked.com/dvl/dvl-serial-protocol/#change-serial-output-protocol-wcp), and [DVL A100/A250 serial protocol](https://docs.waterlinked.com/dvl/dvl-a250_a100-serial-protocol/#change-serial-output-protocol-wcp).

______________________________________________________________________

## 35. Are my settings kept after a reboot or software update?

Applies to: all DVL models

Yes. Settings are stored in the DVL and kept across reboots, power cycles, and software updates to a newer version. Only a factory reset clears them.

We still recommend opening the configuration page after a software update and checking that the settings are as expected. See [Settings are saved](https://docs.waterlinked.com/dvl/configuration/#settings-are-saved) and [Software updates](https://docs.waterlinked.com/dvl/sw-update/index.md).

______________________________________________________________________

## 36. Is the altitude or velocity compensated for roll and pitch?

Applies to: all DVL models

No. `altitude` is the distance to the reflecting surface along the Z axis of the DVL, and `vx`, `vy` and `vz` are given in the frame of the DVL. Roll, pitch and yaw are only output in the dead reckoning report.

To get the height above the seabed in the world frame, correct for tilt with your own attitude source.

See [Roll and pitch](https://docs.waterlinked.com/dvl/axes/#mounting-offset-in-pitch-and-roll).
