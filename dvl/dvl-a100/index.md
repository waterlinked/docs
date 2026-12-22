# DVL A100

The DVL A100 is a compact, high-accuracy Doppler Velocity Log for lightweight and integration-friendly platforms.

It is designed for close-range and mid-range operation up to 100 m altitude, with Ethernet and RS232 serial interfaces for vehicle and topside integrations.

The DVL A100 is part of the same product family as the DVL A250. From a web GUI, configuration, protocol, and integration perspective, the two products are documented together where the behavior is shared. The main differences are operating range, frequency, speed limits, size, weight, depth rating, and physical configuration.

## Key features

- Altitude range from 5 cm to 100 m.
- 4-beam convex Janus transducer array.
- 625 kHz transducer frequency.
- Integrated AHRS for dead reckoning.
- Ethernet and RS232 serial communication.
- TCP JSON API, serial protocol, PD4, and PD6. PD0 is available as an [experimental format](https://docs.waterlinked.com/dvl/dvl-pd-formats/#pd0-protocol).
- Side cable entry and rear O-ring interface versions.

## Mechanical and installation overview

Use the mechanical information together with the common [Installation](https://docs.waterlinked.com/dvl/installation/index.md) guidance. Before final drawings are added, verify dimensions, mounting hole placement, cable routing, and line of sight against the latest product drawing or datasheet.

### Dimensions

- **Diameter**: 90 mm
- **Height**: 34 mm
- **Weight in air**: 0.2 kg
- **Weight in water**: 0.125 kg
- **Depth rating**: 1,000 m or 4,000 m for side-entry cable configuration; rear O-ring interface version rated to 1,000 m
- **Material**: PEEK (housing), Stainless Steel 316 (back plate)

**No dead reckoning on the 4,000 m version**

The 4,000 m version of the DVL A100 does not output orientation (roll, pitch, and yaw) or dead reckoning. Velocity is measured and reported as normal. The dead reckoning report is not sent over the TCP JSON API or the serial protocol. See [DVL versions without dead reckoning](https://docs.waterlinked.com/dvl/dead-reckoning/#dvl-versions-without-dead-reckoning).

### Physical interface versions

The DVL A100 is available in these physical interface versions:

- Side cable entry version with 3 m shielded cable.
- Rear O-ring interface version with 1 m shielded cable.

### Cable dimensions

Cable diameter: 7.8 mm +/- 0.2 mm

The cable diameter is the same for the side-entry, rear O-ring interface and connector versions.

## Mounting holes

Use a rigid mount so the DVL moves with the vehicle or boat. Avoid flexible poles, unsupported brackets, and mounts that can vibrate.

For the mounting holes of both versions, the vehicle mounting interface of the rear O-ring interface version, and standard and precision mounting, see [Mounting interface](https://docs.waterlinked.com/dvl/mounting-interface/index.md). Download the [mounting interface drawing (PDF)](https://www.waterlinked.com/web/content/139397?unique=5597169e8d073e75ffc3fbf9d39e7c823f68e866&download=true&access_token=c4317bae-e62f-4f78-8ba2-188e1fab7972). It is also available under *Downloads & Resources* on the [DVL A100 product page](https://www.waterlinked.com/shop/dvl-a100-1377).

## Transducer numbering

Transducer numbering is useful when comparing web GUI or protocol diagnostics with the physical installation.

Mechanical drawings number the transducers from 1 to 4. Protocol messages and diagnostic logs use zero-based transducer `id` values from 0 to 3. See [Transducer numbering and protocol IDs](https://docs.waterlinked.com/dvl/axes/#transducer-numbering-and-protocol-ids).

## Transducer beam geometry

Keep all beam paths unobstructed. Avoid mounting locations where brackets, frames, skids, cables, thrusters, propellers, or hull structures can intersect the beam paths.

The DVL A100 beam angle is 22.5 degrees.

## Line of sight

Keep a 65° cone below the transducers free of obstructions. The cone starts at the outer edge of the housing face, and the drawing is to scale.

*Diagram with the labels: DVL A100 line of sight (side view); Mounting side up, transducers facing the seabed. Drawn to scale against the other DVL models.; 65°; Keep this 65° cone free of brackets, frames, cables, thrusters and hull; 22.5°; Beam axis; Ø90 mm; 34 mm; Mounting side; Transducers*

The DVL needs a clear acoustic path to the seabed or another reflecting surface. Strong turbulence, bubbles, vibration, and operation very close to the surface can reduce signal quality or cause loss of bottom lock.

For boat-mounted installations, consider the flow around the hull and avoid positions where bubbles or aerated water pass across the transducers. For ROV/AUV installations, avoid mounting directly in thruster wash or near moving parts.

## Datasheet

[Datasheet](https://www.waterlinked.com/web/content/108663?unique=39e82f816d08f4d2270df5a9e9f8b6822e9790fe&download=true)
