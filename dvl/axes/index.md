# Axes

The axis convention is the same for all DVL models. Velocities and dead reckoning output use the vehicle frame. By default, the vehicle frame is the same as the body frame, but it can be adjusted to allow flexible mounting on the vehicle. The velocity report is not compensated for roll and pitch, see [Roll and pitch](#mounting-offset-in-pitch-and-roll).

## Body frame

The DVL outputs velocity in a right-handed body frame:

- **x** points forward.
- **y** points right (starboard).
- **z** points down, toward the transducers (the metal back plate faces up).

The body frame is fixed to the DVL and tilts with it. The velocity report is not compensated for roll and pitch, see [Roll and pitch](#mounting-offset-in-pitch-and-roll).

Seen from above, with forward pointing up and ⊗ marking the **z** axis (pointing into the page, toward the seabed), the two model groups indicate forward differently:

*Diagram with the labels: DVL A50 / A125; z; x (forward); y (right); LED; Cable*

*Diagram with the labels: DVL A100 / A250; z; x (forward); y (right); FWD mark; Back-plate entry; or side entry*

**Finding forward on the device.** On the DVL A50 and DVL A125, the status LED sits at the forward edge and marks **+x**. On the DVL A100 and DVL A250, the status LED faces down (the **z** direction), so forward is instead stamped **FWD** on the metal back plate. On all models the cable is toward the back of the housing, opposite forward (the **−x** side). On the DVL A100 and DVL A250 it enters either from the side or through the back plate (rear O-ring interface), as shown above. The mechanical drawings on the [DVL A100](https://docs.waterlinked.com/dvl/dvl-a100/index.md) and [DVL A250](https://docs.waterlinked.com/dvl/dvl-a250/index.md) pages show the FWD mark and cable position.

### Origin

The origin of the body frame is the point at which the DVL measures velocity: the point on the DVL's central axis where the transducer beam axes intersect. In standard mounting orientation (transducers facing down, metal back plate up), it sits above the metal back plate, where the beam axes meet when extended upward:

*Diagram with the labels: Origin; Back plate; Transducers; Beams (to seabed); d*

The distance from the top of the back plate to the origin (shown as **d** above) depends on the model:

| Model    | Distance from back plate to origin |
| -------- | ---------------------------------- |
| DVL A50  | 28 mm                              |
| DVL A100 | 38 mm                              |
| DVL A125 | 70 mm                              |
| DVL A250 | 84 mm                              |

By default, the body frame and vehicle frame are the same and align with the frame used for dead reckoning.

## Transducer numbering and protocol IDs

Mechanical/transducer diagrams number the transducers from 1 to 4. In protocol messages and diagnostic logs, the transducer `id` uses zero-based numbering from 0 to 3. The `id` is therefore the transducer number minus 1.

## Vehicle frame

The DVL can be mounted at an angle to the forward direction of the vehicle (yaw).

*Diagram with the labels: Body frame; x (Forward); y (Right); z (Down); Vehicle frame; x (Vehicle); y (Vehicle); x (Body); y (Body); θ*

The clockwise angle θ in degrees around the Z axis, in the X-Y plane, from the forward axis of the vehicle to the forward axis of the DVL can be entered as a mounting rotation offset in the [web GUI](https://docs.waterlinked.com/dvl/configuration/index.md), or through the configuration method over the TCP JSON API or serial protocol.

The DVL will then output data in the vehicle frame obtained by rotating the [DVL body frame](#body-frame) anti-clockwise around the Z axis by θ degrees. The X axis of the velocity output will be aligned with the forward axis of the vehicle. At time zero, the X axis of the DVL's dead-reckoning frame will be aligned with the forward axis of the vehicle.

For example:

- If the DVL is mounted back-to-front (cable aligned with the forward axis of the vehicle), the mounting rotation offset should be set to 180 degrees.
- If the A50/A125 is mounted with the LED at 90 degrees clockwise from the forward axis of the vehicle, the mounting rotation offset should be set to 90 degrees.

## Roll and pitch

The DVL gives the velocity report in its own frame. It does not apply roll and pitch to the report. This is the case when the DVL is mounted with a fixed tilt on the vehicle, and when the vehicle rolls and pitches during operation. It applies to all DVL models, including the 4,000 m versions of the DVL A100 and DVL A250, on both Ethernet and serial.

- `vx`, `vy` and `vz` are given in the [body frame](#body-frame). With a mounting rotation offset, the DVL rotates them around the Z axis into the [vehicle frame](#vehicle-frame). This is the only rotation the DVL applies. It never rotates the velocities to a world frame or a levelled frame, also on a DVL with an integrated IMU/AHRS. `vz` is always along the Z axis of the DVL.
- `altitude` is the distance to the reflecting surface along the Z axis of the DVL. It is not the vertical height above the seabed in the world frame.
- Roll, pitch and yaw are only output in the dead reckoning report.

*Diagram with the labels: Seabed; DVL; Tilt; Vertical height; altitude (along z)*

The mounting rotation offset only covers rotation around the Z axis. A mounting offset in roll or pitch cannot be entered in the DVL, so the receiving system must do that rotation.

To get the height above the seabed in the world frame, correct `altitude` for tilt with roll and pitch from your own attitude source. Over a flat seabed, this is a good approximation:

```text
height = altitude * cos(roll) * cos(pitch)
```

Over a sloping or uneven seabed, the result is approximate. The distance measured by each transducer can be used instead. It is in the `transducers` list of the velocity-and-transducer report in the TCP JSON API, and in the transducer report (`wru`) of the serial protocol.
