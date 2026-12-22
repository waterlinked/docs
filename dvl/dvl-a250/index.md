# DVL A250

The [DVL A250](https://www.waterlinked.com/shop/dvl-a250-1372) is the most capable DVL in the lineup, delivering long-range performance while maintaining a compact and efficient design.

Operating at lower frequency for extended reach, the A250 enables reliable velocity measurements at distances up to 250 m, making it suitable for demanding subsea operations.

The DVL A250 combines high performance, a compact 4-beam setup, open interface protocol, and a competitive cost, making it a powerful solution for larger vehicles and deep-water applications.

## Dimensions and FOV

Use the mechanical information together with the common [Installation](https://docs.waterlinked.com/dvl/installation/index.md) guidance. Verify dimensions, mounting hole placement, cable routing, and line of sight against the latest product drawing or datasheet.

### Dimensions

- **Diameter**: 149 mm
- **Height**: 40 mm
- **Weight in air**: 1.65 kg
- **Weight in water**: 0.75 kg
- **Depth rating**: 1,000 m or 4,000 m for side-entry cable configuration; rear O-ring interface version rated to 1,000 m
- **Material**: PEEK (housing), Stainless Steel 316 (back plate)

**No dead reckoning on the 4,000 m version**

The 4,000 m version of the DVL A250 does not output orientation (roll, pitch, and yaw) or dead reckoning. Velocity is measured and reported as normal. The dead reckoning report is not sent over the TCP JSON API or the serial protocol. See [DVL versions without dead reckoning](https://docs.waterlinked.com/dvl/dead-reckoning/#dvl-versions-without-dead-reckoning).

Use the drawings below as mechanical reference for the two A250 interface variants.

### Rear O-ring interface version

*Image: DVL A250 rear O-ring interface mechanical drawing*

### Side cable entry version

*Image: DVL A250 side cable entry mechanical drawing*

### Cable dimensions

Cable diameter: 7.8 mm +/- 0.2 mm

The cable diameter is the same for the side-entry, rear O-ring interface and connector versions.

The DVL A250 is available with side-entry cable and rear O-ring interface options. A Seacon connector option is available for side-entry versions only.

## Mounting holes

Use a rigid mount so the DVL moves with the vehicle or boat. Avoid flexible poles, unsupported brackets, and mounts that can vibrate.

Use the mechanical drawings above as the reference for mounting-hole placement.

For the vehicle mounting interface of the rear O-ring interface version, and for standard and precision mounting, see [Mounting interface](https://docs.waterlinked.com/dvl/mounting-interface/index.md). Download the [mounting interface drawing (PDF)](https://www.waterlinked.com/web/content/139407?unique=665890810fa69948df7214dd54462d724ea2cfa3&download=true&access_token=09b5afbd-8fe6-4ded-b0f7-fc3bb5f165c2). It is also available under *Downloads & Resources* on the [DVL A250 product page](https://www.waterlinked.com/shop/dvl-a250-1372).

## Transducer numbering

Transducer numbering is useful when comparing web GUI or protocol diagnostics with the physical installation.

Mechanical drawings number the transducers from 1 to 4. Protocol messages and diagnostic logs use zero-based transducer `id` values from 0 to 3. See [Transducer numbering and protocol IDs](https://docs.waterlinked.com/dvl/axes/#transducer-numbering-and-protocol-ids).

## Transducer beam geometry

Keep all beam paths unobstructed. Avoid mounting locations where brackets, frames, skids, cables, thrusters, propellers, or hull structures can intersect the beam paths.

The beam angle is 22.5° from vertical.

## Line of sight

Keep a 65° cone below the transducers free of obstructions. The cone starts at the outer edge of the housing face, and the drawing is to scale.

*Diagram with the labels: DVL A250 line of sight (side view); Mounting side up, transducers facing the seabed. Drawn to scale against the other DVL models.; 65°; Keep this 65° cone free of brackets, frames, cables, thrusters and hull; 22.5°; Beam axis; Ø149 mm; 40 mm; Mounting side; Transducers*

The DVL needs a clear acoustic path to the seabed or another reflecting surface. Strong turbulence, bubbles, vibration, and operation very close to the surface can reduce signal quality or cause loss of bottom lock.

For boat-mounted installations, consider the flow around the hull and avoid positions where bubbles or aerated water pass across the transducers. For ROV/AUV installations, avoid mounting directly in thruster wash or near moving parts.

## Datasheet

[Datasheet](https://www.waterlinked.com/web/content/108461?unique=7dbba77aaa00fa0f5a38e5d998abe18965f4ddbe&download=true)
