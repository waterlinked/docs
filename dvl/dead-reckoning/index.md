# Dead reckoning

## Introduction

All our DVLs, except the [versions listed below](#dvl-versions-without-dead-reckoning), run a dead-reckoning algorithm that estimates the orientation and position of the DVL. This uses the velocities calculated by the DVL and its integrated IMU/AHRS.

## Starting dead reckoning

Reset dead reckoning before using the local position estimate. Resetting works the same way on all DVL models: send the `reset_dead_reckoning` command over the TCP JSON API or the `wcr` command over the serial protocol. See the TCP JSON API for [DVL A50/A125](https://docs.waterlinked.com/dvl/dvl-json-protocol/#reset-dead-reckoning) or [DVL A100/A250](https://docs.waterlinked.com/dvl/dvl-a250_a100-json-protocol/#reset-dead-reckoning), and the serial protocol for [DVL A50/A125](https://docs.waterlinked.com/dvl/dvl-serial-protocol/#reset-dead-reckoning-wcr) or [DVL A100/A250](https://docs.waterlinked.com/dvl/dvl-a250_a100-serial-protocol/#reset-dead-reckoning-wcr). On DVL A50/A125 you can also click the **Reset** button in the [dashboard](https://docs.waterlinked.com/dvl/dvl-a50_a125-gui/#dashboard-live-data).

Gyro calibration depends on the model:

- **DVL A50/A125:** calibrate the gyroscope before you reset, by pressing *More -> Calibrate gyro* in the [web GUI](https://docs.waterlinked.com/dvl/dvl-a50_a125-gui/index.md) while the DVL is stationary. For the best result, [calibrate at operating temperature](#gyro-calibration-temperature). The DVL asks for a calibration at every start-up, but [you do not always need a new one](#gyro-calibration-at-startup).
- **DVL A100/A250:** gyro calibration is not available yet and will be added in a future software release. The gyro calibration commands over the [TCP JSON API](https://docs.waterlinked.com/dvl/dvl-a250_a100-json-protocol/#calibrate-gyro) (`calibrate_gyro`) and [serial protocol](https://docs.waterlinked.com/dvl/dvl-a250_a100-serial-protocol/#calibrate-gyro-wcg) (`wcg`) are already accepted, but they currently have no effect on dead reckoning.

### Calibration request at every start-up

The DVL asks you to calibrate the gyro every time it starts, also after a short power cycle. The DVL cannot know how long it has been switched off. If it has not been used for a long time, the temperature may have changed, and a new calibration is then a good idea.

Your last calibration is always saved in the DVL, and it is used until you calibrate again. So you do not need to calibrate every time the DVL asks:

- **You calibrated recently, under similar conditions:** a new calibration is probably not necessary. This is the normal case after a power cycle during the same operation.
- **The DVL has not been used for a long time, or the temperature has changed:** calibrate again.

### Calibrate the gyro at operating temperature

The gyro performs best when it is calibrated at the same temperature as it has during the dive. If possible, calibrate it like this:

1. Put the ROV/AUV with the DVL in the water and let it run until the DVL has reached its operating temperature.
1. Take the vehicle quickly out of the water and place it on a flat, stable surface.
1. Calibrate the gyro while the vehicle is completely still.
1. Put the vehicle back in the water and reset dead reckoning.

Do the calibration quickly, so the DVL does not cool down or heat up in air before it is back in the water.

## Frame

The position, speed, roll, pitch, and yaw angles output by the dead-reckoning algorithm are relative to the frame defined at time zero: the time of the last reset, or startup if no reset has been performed. This frame is defined by the axes of the [vehicle frame](https://docs.waterlinked.com/dvl/axes/#vehicle-frame).

## Speed and position

The speed and position of the DVL are calculated by integrating its acceleration, corrected by the velocity it calculates with acoustic signal processing. A Kalman filter is used; the [roll, pitch, and yaw angles](#orientation) output by the DVL are also part of the input.

When the DVL cannot determine velocity, speed and position are predicted only from acceleration. This will result in large errors, indicated by an increase in the figure of merit (FOM), which is an estimated standard deviation of the position in the X-Y plane.

**Note**

When the DVL is powered on in the air, its position will drift significantly. This should be ignored, and dead reckoning should be [started](#starting-dead-reckoning) in water when ready.

The position of the DVL can be viewed in the web GUI dashboard or fetched by API:

- [DVL A50/A125 web GUI dashboard](https://docs.waterlinked.com/dvl/dvl-a50_a125-gui/#dashboard-live-data)
- [DVL A100/A250 web GUI dashboard](https://docs.waterlinked.com/dvl/dvl-a250_a100-gui/#velocity-and-navigation)
- [DVL A50/A125 TCP JSON API](https://docs.waterlinked.com/dvl/dvl-json-protocol/#dead-reckoning-report)
- [DVL A100/A250 TCP JSON API](https://docs.waterlinked.com/dvl/dvl-a250_a100-json-protocol/#dead-reckoning-report)

## Orientation

The orientation of the DVL is based on the accelerometer and gyroscope measurements from its IMU/AHRS. The orientation is represented by roll, pitch, and yaw angles, and can be viewed in the web GUI dashboard or fetched by API.

- Roll is a rotation around the X axis of the DVL
- Pitch is a rotation around the Y axis of the DVL
- Yaw is a rotation around the Z axis of the DVL

For orientation to function correctly, the DVL must be deployed in accordance with its [axis conventions](https://docs.waterlinked.com/dvl/axes/index.md).

**Note**

A small tilt in the DVL mounting, though it will result in almost no position error with respect to the X and Y axes, may lead to a significant error with respect to the Z axis. This change will be a projection of the true horizontal position onto the Z axis. For example, when the DVL is mounted with 5° tilt and the horizontal displacement of the DVL is 100 m since the last reset, the total displayed distance in the X, Y plane will be 99.6 m, and the Z position will be ±9 m.

When dead reckoning is [reset](#starting-dead-reckoning), the roll, pitch, and yaw angles are set to zero.

## DVL versions without dead reckoning

The DVL versions listed below do not output orientation or dead reckoning.

| Model    | Version | Velocity report | Orientation and dead reckoning |
| -------- | ------- | --------------- | ------------------------------ |
| DVL A100 | 4,000 m | Yes             | Not available                  |
| DVL A250 | 4,000 m | Yes             | Not available                  |

On these versions:

- The velocity report is sent as normal. It contains the velocity the DVL measures acoustically, in the same format as on other versions.
- The dead reckoning output is not available: neither the position (x, y, and z) nor the orientation (roll, pitch, and yaw).
- The dead reckoning report is not sent over the [TCP JSON API](https://docs.waterlinked.com/dvl/dvl-a250_a100-json-protocol/#dead-reckoning-report), and the `wrp` report is not sent over the [serial protocol](https://docs.waterlinked.com/dvl/dvl-a250_a100-serial-protocol/#dead-reckoning-report-wrp).

If your application needs orientation or dead reckoning from the DVL, choose a version that is not listed in the table.

## Yaw drift

**Note**

For DVL A50/A125, yaw drift can be decreased to 0.1-0.3° per minute by [calibration](#starting-dead-reckoning) of the gyroscope. For DVL A100/A250, gyro calibration will be added in a future software release.
