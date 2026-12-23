---
search:
  boost: 2
---

# Modem M16 wiring interface

The tables below show the wiring and pinout of the Modem-M16 interface. Depending on which type is used, the wires may have different colors. 

The [Modem M16 Installation Guide (PDF)](https://www.waterlinked.com/web/content/32131?unique=641b9a810dafb82231182cb096178d09b254f38b) has the same pinout and wiring diagrams, and the mechanical drawings for the Flange and OEM versions.

| Interface             | Colour (OEM)  | Colour (Standard) | Colour (Extended)|
| :---------------------| :---------------- | :---------------  | :---------------  |
| VIN                   | Orange (3V - 4.2V) <span class="swatch c-orange"></span>| Orange (3V - 4.2V) <span class="swatch c-orange"></span>| Orange (10V - 30V) <span class="swatch c-orange"></span>|
| GND                   | Orange-White       <span class="swatch c-orange-white"></span>| Orange-White       <span class="swatch c-orange-white"></span>| Orange-White       <span class="swatch c-orange-white"></span>|
| UART RX               | Blue               <span class="swatch c-blue"></span>| Blue               <span class="swatch c-blue"></span>| NA                |
| UART TX               | Blue-White         <span class="swatch c-blue-white"></span>| Blue-White         <span class="swatch c-blue-white"></span>| NA                |
| Shutdown (Active Low) | Green              <span class="swatch c-green"></span>| Green              <span class="swatch c-green"></span>| NA                |
| RS422 RX+             | NA                | NA                | Blue               <span class="swatch c-blue"></span>|
| RS422 RX-             | NA                | NA                | Blue-White         <span class="swatch c-blue-white"></span>|
| RS422 TX+             | NA                | NA                | Green              <span class="swatch c-green"></span>|
| RS422 TX-             | NA                | NA                | Green-White <span class="swatch c-green-white"></span> |

## Power consumption

| Interface                    | Input voltage | Transmit (Tx) | Receive (Rx) |
| :--------------------------- | :------------ | :------------ | :----------- |
| UART (OEM, Standard, Flange) | 3.0–4.2 V DC  | < 1.1 W       | < 250 mW     |
| RS422 (Extended)             | 10–30 V DC    | < 2.0 W       | < 400 mW     |

Transmit power depends on the selected power level, see [Power Levels](modem-m16-integration.md#power-levels).

!!! warning "Use a clean power supply"
    Power the modem from a clean power supply. Electrical noise from a noisy power supply or DC-DC converter can reduce the performance of the modem. The equipment the modem is connected to should have a clean power supply too.

!!! Note 
    Shutdown line can be used to control the ON/OFF state of the Modem. 
    If Shutdown is left floating, the Modem is ON. If Shutdown is short to GND, the modem is OFF. 
    Shutdown line can be controlled by an external open-drain, open-collector or relay device.
    DO NOT apply voltage to Shutdown line.

    The boot up time when powered on or toggling the shutdown line is approximately 12 ms.  




## Wiring OEM/Standard
![Standard](../img/modem_m16_standard_connection.png)
## Wiring Extended (RS422)
![Extended](../img/modem_m16_extended_connection.png)
