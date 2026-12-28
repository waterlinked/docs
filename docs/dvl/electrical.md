---
search:
  boost: 2
---

# Electrical connection

This page covers the electrical connection for all DVLs: LED signals, wiring and pinout, power, cable shielding, and the serial interface.

!!! tip "First-time setup"
    New to the DVL? The [Quickstart](quickstart.md) covers the full setup path (mount, wire, connect, open the web GUI). This page is the detailed wiring reference; to get on the network afterwards, see [Network setup](networking.md).

Most wiring is common across the DVL models. The serial electrical interface differs:

* DVL A50 and DVL A125 use 3.3 V UART, 5 V tolerant.
* DVL A100 and DVL A250 use RS232.

## LED signals

| Visualization | LED signal | Description |
| :---: | :--- | :--- |
| <span class="swatch swatch-round c-ledoff"></span> | **No green light** | Power is off. |
| <span class="swatch swatch-round c-ledon"></span> | **Fixed green light** | The DVL is powering on. This takes about 30 seconds. |
| <span class="swatch swatch-round c-ledon"></span> <span class="swatch swatch-round c-ledoff"></span> <span class="swatch swatch-round c-ledoff"></span> <span class="swatch swatch-round c-ledoff"></span> | **Flashing green light** (mostly off, slow) | DVL looking for bottom lock. |
| <span class="swatch swatch-round c-ledon"></span> <span class="swatch swatch-round c-ledon"></span> <span class="swatch swatch-round c-ledon"></span> <span class="swatch swatch-round c-ledoff"></span> | **Flashing green light** (mostly on, slow) | DVL has bottom lock. |
| <span class="swatch swatch-round c-ledon"></span> <span class="swatch swatch-round c-ledoff"></span> <span class="swatch swatch-round c-ledon"></span> <span class="swatch swatch-round c-ledoff"></span> | **Flashing green light** (fast) | DVL is in [thermal shutdown](how-to-diagnose.md#thermal-shutdown). |

## Wiring and pinout { #wiring-interface }

All DVL models use the same wire colors. The serial TX and RX wires carry a different electrical interface depending on the model. The last column gives the pin number on the Seacon MC8M connector, for the models where that option is available.

<a id="common-power-and-ethernet-wires"></a><a id="model-specific-serial-wires"></a>

| Interface | Color | Visual | Seacon MC8M pin |
| :--- | :--- | :---: | :---: |
| Negative/Ground | Black | <span class="swatch c-black"></span> | 1 |
| Positive (10–30 Vdc) | Red | <span class="swatch c-red"></span> | 2 |
| ETH RX+ | Green/White | <span class="swatch c-green-white"></span> | 3 |
| ETH RX- | Green | <span class="swatch c-green"></span> | 4 |
| ETH TX- | Orange | <span class="swatch c-orange"></span> | 5 |
| ETH TX+ | Orange/White | <span class="swatch c-orange-white"></span> | 6 |
| Serial TX | Brown/White | <span class="swatch c-brown-white"></span> | 7 |
| Serial RX | Brown | <span class="swatch c-brown"></span> | 8 |
| Shielded wire | Naked/silver | <span class="swatch c-silver"></span> | Not connected |

!!! note "Serial interface type"
    * **DVL A50/A125:** the serial wires are a 3.3 V UART, 5 V tolerant.
    * **DVL A100/A250:** the serial wires are RS232.

    The wire colors and pin numbers are the same for both. See [Terminal / serial interface](#terminal-serial-interface) for the settings of each.

!!! note "Power and serial start-up order"
    Connect ground first. The serial ground and the supply ground must be connected before any signal is applied to the serial pins.

    How the serial pins handle being driven before the DVL is powered depends on the model:

    * **DVL A50/A125:** applying power before driving the serial pins is a conservative recommendation. The UART inputs are protected and tolerate being driven before the DVL is powered, so a delay of a few milliseconds before power comes on is not a problem. What damages the UART is a DC voltage above 5 V on TX or RX. Keep the lines at 3.3 V, with 5 V as the absolute maximum.
    * **DVL A100/A250:** the RS232 inputs tolerate being driven while the DVL is unpowered. No particular start-up order is needed.

## Seacon connector option

The Seacon connector option is available for:

* DVL A50.
* DVL A100 side-entry versions only.
* DVL A250 side-entry versions only.

<a id="dvl-a50a100a250-seacon-mc8m-connector"></a>

The pin numbers of the Seacon MC8M connector are in the last column of the [wiring table](#wiring-interface). The serial pins 7 and 8 follow the serial interface type of the model: UART on the DVL A50, RS232 on the DVL A100 and DVL A250.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 345" fill="currentColor" font-size="12" style="max-width: 640px;" role="img" aria-label="Seacon MC8M connector, face view of the male pins on the DVL cable, with pin numbers and signals">
  <text x="20" y="26" font-size="14" font-weight="bold">MC8M connector, face view of the male pins on the DVL cable</text>
  <text x="20" y="44" font-size="11" opacity="0.75">Pin fill shows the wire color. The mating female connector shows the same positions mirrored.</text>
  <circle cx="230" cy="190" r="112" fill="currentColor" fill-opacity="0.10" stroke="currentColor" stroke-width="2"/>
  <circle cx="230" cy="190" r="102" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.6"/>
  <circle cx="230.0" cy="176.0" r="15" fill="#1a1a1a" stroke="currentColor" stroke-width="1.6"/>
  <circle cx="230.0" cy="176.0" r="7.5" fill="#ffffff" stroke="#1a1a1a" stroke-width="0.8"/>
  <text x="230.0" y="180.0" text-anchor="middle" font-size="10" font-weight="bold" fill="#1a1a1a">1</text>
  <circle cx="285.2" cy="134.8" r="15" fill="#d32f2f" stroke="currentColor" stroke-width="1.6"/>
  <circle cx="285.2" cy="134.8" r="7.5" fill="#ffffff" stroke="#1a1a1a" stroke-width="0.8"/>
  <text x="285.2" y="138.8" text-anchor="middle" font-size="10" font-weight="bold" fill="#1a1a1a">2</text>
  <circle cx="308.0" cy="190.0" r="15" fill="#ffffff" stroke="currentColor" stroke-width="1.6"/>
  <rect x="293.8" y="187.0" width="28.5" height="6" fill="#2e7d32"/>
  <circle cx="308.0" cy="190.0" r="15" fill="none" stroke="currentColor" stroke-width="1.6"/>
  <circle cx="308.0" cy="190.0" r="7.5" fill="#ffffff" stroke="#1a1a1a" stroke-width="0.8"/>
  <text x="308.0" y="194.0" text-anchor="middle" font-size="10" font-weight="bold" fill="#1a1a1a">3</text>
  <circle cx="285.2" cy="245.2" r="15" fill="#2e7d32" stroke="currentColor" stroke-width="1.6"/>
  <circle cx="285.2" cy="245.2" r="7.5" fill="#ffffff" stroke="#1a1a1a" stroke-width="0.8"/>
  <text x="285.2" y="249.2" text-anchor="middle" font-size="10" font-weight="bold" fill="#1a1a1a">4</text>
  <circle cx="230.0" cy="268.0" r="15" fill="#ef6c00" stroke="currentColor" stroke-width="1.6"/>
  <circle cx="230.0" cy="268.0" r="7.5" fill="#ffffff" stroke="#1a1a1a" stroke-width="0.8"/>
  <text x="230.0" y="272.0" text-anchor="middle" font-size="10" font-weight="bold" fill="#1a1a1a">5</text>
  <circle cx="174.8" cy="245.2" r="15" fill="#ffffff" stroke="currentColor" stroke-width="1.6"/>
  <rect x="160.6" y="242.2" width="28.5" height="6" fill="#ef6c00"/>
  <circle cx="174.8" cy="245.2" r="15" fill="none" stroke="currentColor" stroke-width="1.6"/>
  <circle cx="174.8" cy="245.2" r="7.5" fill="#ffffff" stroke="#1a1a1a" stroke-width="0.8"/>
  <text x="174.8" y="249.2" text-anchor="middle" font-size="10" font-weight="bold" fill="#1a1a1a">6</text>
  <circle cx="152.0" cy="190.0" r="15" fill="#ffffff" stroke="currentColor" stroke-width="1.6"/>
  <rect x="137.8" y="187.0" width="28.5" height="6" fill="#5d4037"/>
  <circle cx="152.0" cy="190.0" r="15" fill="none" stroke="currentColor" stroke-width="1.6"/>
  <circle cx="152.0" cy="190.0" r="7.5" fill="#ffffff" stroke="#1a1a1a" stroke-width="0.8"/>
  <text x="152.0" y="194.0" text-anchor="middle" font-size="10" font-weight="bold" fill="#1a1a1a">7</text>
  <circle cx="174.8" cy="134.8" r="15" fill="#5d4037" stroke="currentColor" stroke-width="1.6"/>
  <circle cx="174.8" cy="134.8" r="7.5" fill="#ffffff" stroke="#1a1a1a" stroke-width="0.8"/>
  <text x="174.8" y="138.8" text-anchor="middle" font-size="10" font-weight="bold" fill="#1a1a1a">8</text>
  <rect x="400" y="94" width="18" height="12" rx="2" fill="#1a1a1a" stroke="currentColor" stroke-width="0.8"/>
  <text x="428" y="104" font-weight="bold">1</text>
  <text x="446" y="104">Negative/Ground</text>
  <rect x="400" y="124" width="18" height="12" rx="2" fill="#d32f2f" stroke="currentColor" stroke-width="0.8"/>
  <text x="428" y="134" font-weight="bold">2</text>
  <text x="446" y="134">Positive (10–30 Vdc)</text>
  <rect x="400" y="154" width="18" height="12" rx="2" fill="#ffffff" stroke="currentColor" stroke-width="0.8"/>
  <rect x="401" y="158" width="16" height="4" fill="#2e7d32"/>
  <text x="428" y="164" font-weight="bold">3</text>
  <text x="446" y="164">ETH RX+</text>
  <rect x="400" y="184" width="18" height="12" rx="2" fill="#2e7d32" stroke="currentColor" stroke-width="0.8"/>
  <text x="428" y="194" font-weight="bold">4</text>
  <text x="446" y="194">ETH RX-</text>
  <rect x="400" y="214" width="18" height="12" rx="2" fill="#ef6c00" stroke="currentColor" stroke-width="0.8"/>
  <text x="428" y="224" font-weight="bold">5</text>
  <text x="446" y="224">ETH TX-</text>
  <rect x="400" y="244" width="18" height="12" rx="2" fill="#ffffff" stroke="currentColor" stroke-width="0.8"/>
  <rect x="401" y="248" width="16" height="4" fill="#ef6c00"/>
  <text x="428" y="254" font-weight="bold">6</text>
  <text x="446" y="254">ETH TX+</text>
  <rect x="400" y="274" width="18" height="12" rx="2" fill="#ffffff" stroke="currentColor" stroke-width="0.8"/>
  <rect x="401" y="278" width="16" height="4" fill="#5d4037"/>
  <text x="428" y="284" font-weight="bold">7</text>
  <text x="446" y="284">Serial TX</text>
  <rect x="400" y="304" width="18" height="12" rx="2" fill="#5d4037" stroke="currentColor" stroke-width="0.8"/>
  <text x="428" y="314" font-weight="bold">8</text>
  <text x="446" y="314">Serial RX</text>
  <text x="230" y="324" text-anchor="middle" font-size="11" opacity="0.8">The cable shield is not connected to the connector.</text>
</svg>

## Power specifications

| Specification | DVL A50 | DVL A100 | DVL A125 | DVL A250 |
| :--- | :--- | :--- |:--- |:--- |
| Input voltage | 10–30 Vdc | 10–30 Vdc | 10–30 Vdc | 10–30 Vdc |
| Power consumption, average | 4 W | 8 W | 4 W | 8 W |
| Power-on current surge | 35 W | 30 W | 35 W | 30 W |

!!! warning "Use a clean power supply"
    Power the DVL from a clean power supply. Electrical noise from a noisy power supply or DC-DC converter can give weak or noisy measurements.

!!! note "Electrical noise from connected equipment"
    A clean power supply for the DVL is not always enough. If the DVL's Ethernet is connected to a switch, computer or media converter with a noisy power supply or DC-DC converter, that noise can reach the DVL through the Ethernet cable. Power the connected equipment from a clean supply too.

## Common-mode choke for noisy vehicles (optional) { #common-mode-choke }

!!! tip "Not required, but it can help on a noisy vehicle"
    A common-mode choke is an optional filter for the power wires of the DVL cable. Consider it only when the power system of the vehicle disturbs the DVL. Not every installation needs it.

**Symptom:** the noise level of the DVL rises when the thrusters run, and the range gets shorter. To check, compare the `nsd` value of each transducer with the thrusters off and on. `nsd` is in the transducer reports of the TCP JSON API ([A50/A125](dvl-json-protocol.md), [A100/A250](dvl-a250_a100-json-protocol.md)) and the serial protocol ([A50/A125](dvl-serial-protocol.md), [A100/A250](dvl-a250_a100-serial-protocol.md)). It is a negative number in dBm, and a value closer to zero means more noise.

**Cause:** electronic speed controllers (ESCs) and other switching power electronics create noise at multiples of their switching frequency. An ESC that switches at 20–30 kHz can therefore create noise in the frequency band the DVL listens to. This noise can travel to the DVL as common-mode noise, which means that it is the same on the positive and the negative power wire.

**Fix:** first [find the source of the noise](how-to-diagnose.md#weak-signal-or-noisy-measurements), use a [clean power supply](#power-specifications) and [connect the shield](#connecting-the-shield). If noise from the vehicle still reaches the DVL through the power wires, fit a common-mode choke in series with them.

**Where to place it:** at the vehicle end of the DVL cable, close to the source of the noise. In our test, the same choke at the DVL end had little effect.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 290" fill="currentColor" font-size="12" style="max-width: 680px;" role="img" aria-label="Wiring sketch: a common-mode choke at the vehicle end of the DVL cable. The red positive wire goes through one winding and the black negative wire through the other. The Ethernet and serial wires go past the choke.">
  <text x="20" y="24" font-size="14" font-weight="bold">Common-mode choke at the vehicle end of the DVL cable</text>
  <text x="20" y="42" font-size="11" opacity="0.75">Only the two power wires go through the choke. Not to scale.</text>
  <rect x="20" y="60" width="350" height="190" rx="8" fill="currentColor" fill-opacity="0.05" stroke="currentColor" stroke-width="1.4" stroke-dasharray="6 4"/>
  <text x="32" y="80" font-weight="bold">Vehicle (ROV/AUV)</text>
  <rect x="36" y="96" width="112" height="76" rx="5" fill="currentColor" fill-opacity="0.10" stroke="currentColor" stroke-width="1.4"/>
  <text x="92" y="126" text-anchor="middle">Power supply</text>
  <text x="92" y="143" text-anchor="middle" font-size="11">10–30 Vdc</text>
  <rect x="36" y="194" width="112" height="40" rx="5" fill="currentColor" fill-opacity="0.10" stroke="currentColor" stroke-width="1.4"/>
  <text x="92" y="218" text-anchor="middle">Computer</text>
  <rect x="222" y="92" width="96" height="84" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/>
  <text x="270" y="84" text-anchor="middle" font-weight="bold">Choke</text>
  <g fill="none" stroke="#d32f2f" stroke-width="2.6">
    <path d="M148,114 H238 a8,8 0 0 0 16,0 a8,8 0 0 0 16,0 a8,8 0 0 0 16,0 a8,8 0 0 0 16,0 H560"/>
  </g>
  <g fill="none" stroke="currentColor" stroke-width="2.6">
    <path d="M148,154 H238 a8,8 0 0 1 16,0 a8,8 0 0 1 16,0 a8,8 0 0 1 16,0 a8,8 0 0 1 16,0 H560"/>
  </g>
  <line x1="238" y1="132" x2="302" y2="132" stroke="currentColor" stroke-width="1.4"/>
  <line x1="238" y1="136" x2="302" y2="136" stroke="currentColor" stroke-width="1.4"/>
  <circle cx="231" cy="122" r="2.8"/>
  <circle cx="231" cy="146" r="2.8"/>
  <line x1="148" y1="214" x2="560" y2="214" stroke="currentColor" stroke-width="2" stroke-dasharray="7 4"/>
  <text x="465" y="106" text-anchor="middle" font-size="11">Red, positive</text>
  <text x="465" y="146" text-anchor="middle" font-size="11">Black, negative</text>
  <text x="465" y="206" text-anchor="middle" font-size="11">Ethernet and serial</text>
  <rect x="560" y="92" width="100" height="142" rx="5" fill="currentColor" fill-opacity="0.10" stroke="currentColor" stroke-width="1.4"/>
  <text x="610" y="168" text-anchor="middle" font-size="14" font-weight="bold">DVL</text>
  <line x1="372" y1="250" x2="558" y2="250" stroke="currentColor" stroke-width="1"/>
  <line x1="372" y1="245" x2="372" y2="255" stroke="currentColor" stroke-width="1"/>
  <line x1="558" y1="245" x2="558" y2="255" stroke="currentColor" stroke-width="1"/>
  <text x="465" y="268" text-anchor="middle" font-size="11">DVL cable</text>
  <text x="20" y="276" font-size="11" opacity="0.75">Dots: the side of each winding that faces the power supply.</text>
</svg>

When you choose and fit the choke:

* Use a choke with two windings. Lead the red wire through one winding and the black wire through the other, in the same direction (see the dots in the sketch).
* Choose one with high common-mode attenuation around the [frequency of your DVL model](overview.md#dvl-comparison), not only at the switching frequency of the ESC. The datasheet of the choke normally shows this as a curve. Expect less reduction in the vehicle than the curve shows. We tested this on the DVL A250 (250 kHz), where chokes with much lower attenuation at that frequency had little or no effect.
* Check the rated current. It must cover the power-on surge at your lowest supply voltage. At 10 V, the surge is 35 W / 10 V = 3.5 A for the DVL A50 and DVL A125, and 30 W / 10 V = 3.0 A for the DVL A100 and DVL A250. A higher supply voltage lowers the current.
* The choke adds resistance. Check that the DVL still gets at least 10 V.
* Protect the choke from water, for example inside the electronics housing of the vehicle.
* If you use the serial interface, check that it still works with the choke fitted.

**Which choke to use:** we have tested one choke, on the DVL A250. The chokes for the other models are theoretical suggestions, chosen from their datasheets.

| DVL model | Frequency | Choke (Würth Elektronik) | Rated current | Attenuation at this frequency, from the datasheet curve | Basis |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **DVL A250** | 250 kHz | [7448040435](https://www.we-online.com/components/products/datasheet/7448040435.pdf) | 3.5 A | About 49 dB | **Tested:** about 12 dB lower average receiver noise with the thrusters at full power |
| **DVL A125** | 420 kHz | [7448050530](https://www.we-online.com/components/products/datasheet/7448050530.pdf) | 5 A | About 48 dB | Theoretical, not tested |
| **DVL A100** | 625 kHz | [7448050530](https://www.we-online.com/components/products/datasheet/7448050530.pdf) | 5 A | About 46 dB | Theoretical, not tested |
| **DVL A50** | 1 MHz | [7448040515](https://www.we-online.com/components/products/datasheet/7448040515.pdf) | 5 A | About 45 dB | Theoretical, not tested |

!!! warning "Theoretical means not tested"
    We have not tested a choke with the DVL A50, DVL A100 or DVL A125. The suggested chokes have high common-mode attenuation at the frequency of the model, and their rated current covers its power-on surge at 10 V. We do not know how much they reduce the noise in a real vehicle. Compare the `nsd` values with and without the choke in your own installation.

!!! note "What we measured with the DVL A250"
    With the thrusters at full power, the choke lowered the average receiver noise by about 12 dB. We tested one DVL A250 on a battery-powered ROV in a fresh-water tank, with a Würth Elektronik 7448040435 choke (35 mH, rated 3.5 A) at the ROV end of the cable. The test measured noise, not range. The result can be different on other vehicles and other DVL models.

## Shielded cable information

Shielded DVL cable helps protect the communication and power lines from external electromagnetic interference (EMI) and radio frequency interference (RFI). The DVL electronics are not internally connected to the shield; it is up to the user to decide whether and how to connect the shield.

!!! note
    For DVL A50, shielded cables were introduced autumn 2024.

    All DVL A125 units are delivered with shielded cable.

### Connecting the shield

For optimal performance, especially when mounted on an ROV (Remotely Operated Vehicle) or AUV (Autonomous Underwater Vehicle), connect the shield to reduce the impact of interference on communication and power signals. The most common connection methods are:

1. **Chassis ground**: Connect the shield to the chassis of the ROV/AUV. This gives the shield a path to ground for noise and interference, and the vehicle chassis often acts as a common grounding reference.
2. **Common ground**: Connect the shield to the common electrical ground of the ROV/AUV. This may be used when the electrical and signal systems are designed to share a common ground.

### Recommendation

We recommend connecting the shield to the **chassis ground** of the ROV or AUV if possible. If your system design uses a common electrical ground, that option can also be considered.

Ground the shield at one end only to avoid ground loops, unless your system design requires grounding at both ends.

## Terminal / serial interface

All DVL models use the same serial settings: baud rate (baudrate) 115200, 8N1 and no flow control. The electrical interface differs between the models.

### DVL A50 and DVL A125 serial interface { #dvl-a50-and-dvl-a125-serial-interface }

DVL A50 and DVL A125 use the same 3.3 V UART interface, 5 V tolerant.

| Setting | Value |
| :--- | :--- |
| Interface | 3.3 V UART, 5 V tolerant (5 V absolute maximum) |
| Baud rate | 115200 |
| Data/parity/stop | 8N1 |
| Flow control | None |

!!! warning
    There can be a momentary (<10 us) power spike (~5 V) on the UART lines when power is applied to the DVL, which may damage equipment that is not 5 V tolerant.

The serial output is enabled by default. See the [DVL A50/A125 serial protocol](dvl-serial-protocol.md#serial-protocol).

### DVL A100 and DVL A250 serial interface { #dvl-a100-and-dvl-a250-serial-interface }

DVL A100 and DVL A250 use a standard RS232 serial interface.

| Setting | Value |
| :--- | :--- |
| Interface | RS232 |
| Baud rate | 115200 |
| Data/parity/stop | 8N1 |
| Flow control | None |

!!! note "Serial output is disabled by default"
    DVL A100 and DVL A250 do not send reports over RS232 until the serial output is enabled in the web GUI or with the `wcp` command over serial. Serial commands and hardware triggering work regardless. See [Serial output is disabled by default on DVL A100/A250](integration.md#serial-output-is-disabled-by-default-on-dvl-a100a250).

See the [DVL A100/A250 serial protocol](dvl-a250_a100-serial-protocol.md#serial-protocol).
