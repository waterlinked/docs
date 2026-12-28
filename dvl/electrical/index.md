# Electrical connection

This page covers the electrical connection for all DVLs: LED signals, wiring and pinout, power, cable shielding, and the serial interface.

**First-time setup**

New to the DVL? The [Quickstart](https://docs.waterlinked.com/dvl/quickstart/index.md) covers the full setup path (mount, wire, connect, open the web GUI). This page is the detailed wiring reference; to get on the network afterwards, see [Network setup](https://docs.waterlinked.com/dvl/networking/index.md).

Most wiring is common across the DVL models. The serial electrical interface differs:

- DVL A50 and DVL A125 use 3.3 V UART, 5 V tolerant.
- DVL A100 and DVL A250 use RS232.

## LED signals

| Visualization | LED signal                                  | Description                                                                                       |
| ------------- | ------------------------------------------- | ------------------------------------------------------------------------------------------------- |
|               | **No green light**                          | Power is off.                                                                                     |
|               | **Fixed green light**                       | The DVL is powering on. This takes about 30 seconds.                                              |
|               | **Flashing green light** (mostly off, slow) | DVL looking for bottom lock.                                                                      |
|               | **Flashing green light** (mostly on, slow)  | DVL has bottom lock.                                                                              |
|               | **Flashing green light** (fast)             | DVL is in [thermal shutdown](https://docs.waterlinked.com/dvl/how-to-diagnose/#thermal-shutdown). |

## Wiring and pinout

All DVL models use the same wire colors. The serial TX and RX wires carry a different electrical interface depending on the model. The last column gives the pin number on the Seacon MC8M connector, for the models where that option is available.

| Interface            | Color        | Visual | Seacon MC8M pin |
| -------------------- | ------------ | ------ | --------------- |
| Negative/Ground      | Black        |        | 1               |
| Positive (10–30 Vdc) | Red          |        | 2               |
| ETH RX+              | Green/White  |        | 3               |
| ETH RX-              | Green        |        | 4               |
| ETH TX-              | Orange       |        | 5               |
| ETH TX+              | Orange/White |        | 6               |
| Serial TX            | Brown/White  |        | 7               |
| Serial RX            | Brown        |        | 8               |
| Shielded wire        | Naked/silver |        | Not connected   |

**Serial interface type**

- **DVL A50/A125:** the serial wires are a 3.3 V UART, 5 V tolerant.
- **DVL A100/A250:** the serial wires are RS232.

The wire colors and pin numbers are the same for both. See [Terminal / serial interface](#terminal-serial-interface) for the settings of each.

**Power and serial start-up order**

Connect ground first. The serial ground and the supply ground must be connected before any signal is applied to the serial pins.

How the serial pins handle being driven before the DVL is powered depends on the model:

- **DVL A50/A125:** applying power before driving the serial pins is a conservative recommendation. The UART inputs are protected and tolerate being driven before the DVL is powered, so a delay of a few milliseconds before power comes on is not a problem. What damages the UART is a DC voltage above 5 V on TX or RX. Keep the lines at 3.3 V, with 5 V as the absolute maximum.
- **DVL A100/A250:** the RS232 inputs tolerate being driven while the DVL is unpowered. No particular start-up order is needed.

## Seacon connector option

The Seacon connector option is available for:

- DVL A50.
- DVL A100 side-entry versions only.
- DVL A250 side-entry versions only.

The pin numbers of the Seacon MC8M connector are in the last column of the [wiring table](#wiring-interface). The serial pins 7 and 8 follow the serial interface type of the model: UART on the DVL A50, RS232 on the DVL A100 and DVL A250.

*Diagram with the labels: MC8M connector, face view of the male pins on the DVL cable; Pin fill shows the wire color. The mating female connector shows the same positions mirrored.; 1; 2; 3; 4; 5; 6; 7; 8; Negative/Ground; Positive (10–30 Vdc); ETH RX+; ETH RX-; ETH TX-; ETH TX+; Serial TX; Serial RX; The cable shield is not connected to the connector.*

## Power specifications

| Specification              | DVL A50   | DVL A100  | DVL A125  | DVL A250  |
| -------------------------- | --------- | --------- | --------- | --------- |
| Input voltage              | 10–30 Vdc | 10–30 Vdc | 10–30 Vdc | 10–30 Vdc |
| Power consumption, average | 4 W       | 8 W       | 4 W       | 8 W       |
| Power-on current surge     | 35 W      | 30 W      | 35 W      | 30 W      |

**Use a clean power supply**

Power the DVL from a clean power supply. Electrical noise from a noisy power supply or DC-DC converter can give weak or noisy measurements.

**Electrical noise from connected equipment**

A clean power supply for the DVL is not always enough. If the DVL's Ethernet is connected to a switch, computer or media converter with a noisy power supply or DC-DC converter, that noise can reach the DVL through the Ethernet cable. Power the connected equipment from a clean supply too.

## Shielded cable information

Shielded DVL cable helps protect the communication and power lines from external electromagnetic interference (EMI) and radio frequency interference (RFI). The DVL electronics are not internally connected to the shield; it is up to the user to decide whether and how to connect the shield.

**Note**

For DVL A50, shielded cables were introduced autumn 2024.

All DVL A125 units are delivered with shielded cable.

### Connecting the shield

For optimal performance, especially when mounted on an ROV (Remotely Operated Vehicle) or AUV (Autonomous Underwater Vehicle), connect the shield to reduce the impact of interference on communication and power signals. The most common connection methods are:

1. **Chassis ground**: Connect the shield to the chassis of the ROV/AUV. This gives the shield a path to ground for noise and interference, and the vehicle chassis often acts as a common grounding reference.
1. **Common ground**: Connect the shield to the common electrical ground of the ROV/AUV. This may be used when the electrical and signal systems are designed to share a common ground.

### Recommendation

We recommend connecting the shield to the **chassis ground** of the ROV or AUV if possible. If your system design uses a common electrical ground, that option can also be considered.

Ground the shield at one end only to avoid ground loops, unless your system design requires grounding at both ends.

## Terminal / serial interface

All DVL models use the same serial settings: baud rate (baudrate) 115200, 8N1 and no flow control. The electrical interface differs between the models.

### DVL A50 and DVL A125 serial interface

DVL A50 and DVL A125 use the same 3.3 V UART interface, 5 V tolerant.

| Setting          | Value                                           |
| ---------------- | ----------------------------------------------- |
| Interface        | 3.3 V UART, 5 V tolerant (5 V absolute maximum) |
| Baud rate        | 115200                                          |
| Data/parity/stop | 8N1                                             |
| Flow control     | None                                            |

**Warning**

There can be a momentary (\<10 us) power spike (~5 V) on the UART lines when power is applied to the DVL, which may damage equipment that is not 5 V tolerant.

The serial output is enabled by default. See the [DVL A50/A125 serial protocol](https://docs.waterlinked.com/dvl/dvl-serial-protocol/#serial-protocol).

### DVL A100 and DVL A250 serial interface

DVL A100 and DVL A250 use a standard RS232 serial interface.

| Setting          | Value  |
| ---------------- | ------ |
| Interface        | RS232  |
| Baud rate        | 115200 |
| Data/parity/stop | 8N1    |
| Flow control     | None   |

**Serial output is disabled by default**

DVL A100 and DVL A250 do not send reports over RS232 until the serial output is enabled in the web GUI or with the `wcp` command over serial. Serial commands and hardware triggering work regardless. See [Serial output is disabled by default on DVL A100/A250](https://docs.waterlinked.com/dvl/integration/#serial-output-is-disabled-by-default-on-dvl-a100a250).

See the [DVL A100/A250 serial protocol](https://docs.waterlinked.com/dvl/dvl-a250_a100-serial-protocol/#serial-protocol).
