# Introduction

## Underwater GPS G2

[Buy Underwater GPS G2 here!](https://waterlinked.com/underwater-gps-g2)

The [Underwater GPS G2](https://www.waterlinked.com/underwater-gps) is a robust and reliable acoustic positioning system with a range of up to 300m (R300 edition). The purpose of the system is to give a live GPS position of ROVs, divers and other moving objects below the water surface.

**Tip**

We offer a live [demo](https://demo.waterlinked.com) of the GUI of the UGPS G2 system. It runs on simulated data designed to illustrate various GUI features; this data is not necessarily realistic in all aspects!

The Underwater GPS G2 system is based upon Short Baseline (SBL) acoustic positioning. A locator ([U1](https://docs.waterlinked.com/underwater-gps/locators/locator-u1/index.md), [A1](https://docs.waterlinked.com/underwater-gps/locators/locator-a1/index.md), or [D1](https://docs.waterlinked.com/underwater-gps/locators/locator-d1/index.md)) is attached to the device to be positioned. It functions as a beacon, sending out acoustic signals. Near the surface, either an [antenna](https://docs.waterlinked.com/underwater-gps/antenna/index.md) containing four receivers is lowered into the water, or four loose [receivers](https://docs.waterlinked.com/underwater-gps/receiver-d1/index.md) are lowered into the water. These listen for the beacon signals.

Time-of-flight from the locator to each of the four receivers is used in an innovative algorithm to calculate the position of the locator relative to the UGPS G2 topside unit. We refer to as the *acoustic position*. The UGPS G2 system obtains a *global position* by combining this acoustic position with the global GPS coordinates of the topside unit. This may be provided by the topside unit's in-built GPS antenna, or, for greater precision, passed in externally by means of the UGPS G2 [API](https://docs.waterlinked.com/underwater-gps/integration/api/index.md). This API provides output of both the acoustic and global positions calculated by the UGPS G2 system, as well as comprehensive programmatic configuration of the system.

Compared to USBL systems, the UGPS G2 system has the advantage of working well in challenging environments, for example shallow water, or reflective environments such as near ship hulls, in fish cages, near harbour installations, inside water tanks, etc.

## Features

- Range up to 300m (R300 version only)
- Quick deployment using an [antenna](https://docs.waterlinked.com/underwater-gps/antenna/index.md)
- WiFi connectivity
- Integrated global GPS antenna
- Interface supporting [BlueROV2 hardware integration](https://docs.waterlinked.com/underwater-gps/integration/bluerov-integration/index.md)
- Simple and quick updating of firmware/software

## Kit content

- 1 x Underwater GPS Topside housing with Master-D1 and WiFi dongle
- 4 x Receiver-D1 with 10m cable / 1 x Antenna
- 1 x Locator U1/A1/D1
- 1 x 5m power cable

## Warnings

Please read the following carefully before the UGPS G2 system is installed and used for the first time.

| Topic                                | Warning                                                                                                                                                                                                                                                       |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Operation medium**                 | The Underwater GPS G2 system is designed only to work in water. It will not work if the locator and/or antenna/receivers are out of water.                                                                                                                    |
| **Max voltage**                      | The absolute maximum voltage rating of the equipment is 30V. Voltages above this will damage the electronics.                                                                                                                                                 |
| **Temperature**                      | Make sure the system does not overheat. Avoid placing it in direct sunlight over extended periods of time.                                                                                                                                                    |
| **Salt water**                       | The contents of the topside housing will corrode and/or short if in contact with salt water. Keep the housing lid closed when in the field to avoid salt water getting inside.                                                                                |
| **Force**                            | Avoid using excessive force on connectors, screws and other parts of the system, as this can lead to mechanical failure.                                                                                                                                      |
| **Locator U1**                       | **Always charge the Locator-U1 before operation.** See the [U1 charging procedure](https://docs.waterlinked.com/underwater-gps/locators/locator-u1/#charging).                                                                                                |
| **External position and U1**         | You can use external position data to give a better position estimate, however, if using the U1 the topside will still need GPS lock for time synchronization purposes.                                                                                       |
| **Implementing an external compass** | In a static environment manually setting the current heading based on a reliable compass will be sufficient. In more dynamic/challenging environments it is necessary to provide compass heading from an external compass, to achieve accurate position data. |

## Discussion

If you have questions, you are very welcome to contact our [customer support](https://waterlinked.com/support), where we will be happy to help you.

## Datasheet

[Datasheet](https://waterlinked.com/datasheets/ugps-g2-standard)
