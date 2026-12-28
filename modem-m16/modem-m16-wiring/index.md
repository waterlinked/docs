# Modem M16 wiring interface

The tables below show the wiring and pinout of the Modem-M16 interface. Depending on which type is used, the wires may have different colors.

The [Modem M16 Installation Guide (PDF)](https://www.waterlinked.com/web/content/32131?unique=641b9a810dafb82231182cb096178d09b254f38b) has the same pinout and wiring diagrams, and the mechanical drawings for the Flange and OEM versions.

| Interface             | Colour (OEM)       | Colour (Standard)  | Colour (Extended)  |
| --------------------- | ------------------ | ------------------ | ------------------ |
| VIN                   | Orange (3V - 4.2V) | Orange (3V - 4.2V) | Orange (10V - 30V) |
| GND                   | Orange-White       | Orange-White       | Orange-White       |
| UART RX               | Blue               | Blue               | NA                 |
| UART TX               | Blue-White         | Blue-White         | NA                 |
| Shutdown (Active Low) | Green              | Green              | NA                 |
| RS422 RX+             | NA                 | NA                 | Blue               |
| RS422 RX-             | NA                 | NA                 | Blue-White         |
| RS422 TX+             | NA                 | NA                 | Green              |
| RS422 TX-             | NA                 | NA                 | Green-White        |

## Power consumption

| Interface                    | Input voltage | Transmit (Tx) | Receive (Rx) |
| ---------------------------- | ------------- | ------------- | ------------ |
| UART (OEM, Standard, Flange) | 3.0–4.2 V DC  | < 1.1 W       | < 250 mW     |
| RS422 (Extended)             | 10–30 V DC    | < 2.0 W       | < 400 mW     |

Transmit power depends on the selected power level, see [Power Levels](https://docs.waterlinked.com/modem-m16/modem-m16-integration/#power-levels).

**Use a clean power supply**

Power the modem from a clean power supply. Electrical noise from a noisy power supply or DC-DC converter can reduce the performance of the modem. The equipment the modem is connected to should have a clean power supply too.

**Note**

Shutdown line can be used to control the ON/OFF state of the Modem. If Shutdown is left floating, the Modem is ON. If Shutdown is short to GND, the modem is OFF. Shutdown line can be controlled by an external open-drain, open-collector or relay device. DO NOT apply voltage to Shutdown line.

The boot up time when powered on or toggling the shutdown line is approximately 12 ms.

## Wiring OEM/Standard

*Image: Standard*

## Wiring Extended (RS422)

*Image: Extended*
