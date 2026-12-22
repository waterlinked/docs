# Integrating onto BlueROV2

______________________________________________________________________

## Introduction

This is a manual on how to install the Water Linked Sonar 3D-15 for the BlueROV2. Documentation and information about the BlueROV2 can be found at:

- [BlueRobotics Help Center](https://bluerobotics.com/help-center/)
- [BlueRobotics Contact Us](https://bluerobotics.com/contact/)
- [BlueRobotics Technical Reference](https://bluerobotics.com/learn/technical-reference/)

______________________________________________________________________

## What's in the box

The Sonar 3D-15 from Water Linked is normally shipped with an attached I/O Interface board.

______________________________________________________________________

## Prerequisites

Before starting the integration, ensure you have all the necessary tools and parts ready.

### Tools Required

- Soldering iron and solder
- Wire strippers / cutters
- Heat gun or lighter (for heat shrink)
- Small flathead screwdriver
- Hex key set (for opening ROV and mounting)

### Parts Required

- **[BlueROV2 Roof Rack](https://bluerobotics.com/store/rov/bluerov2-accessories/rov-roof-rack/)**: To mount the sonar.
- **Sonar Mount**: Custom mount for Sonar 3D-15.
  - *Download the example [3D step file](https://docs.waterlinked.com/sonar-3d/stp_files/sonar_mount_1.stp)*
- **Mounting Screws**:
  - 4x M4 screws (length depends on mount thickness) for Sonar-to-Mount.
  - 4x M4 screws + nuts + washers for Mount-to-ROV.
- **Connectors**:
  - 2x Spade connectors (or ring terminals) for power.
  - 1x JST 4-pin connector (GH type usually used with BlueROV2 devices, verify pitch).
- **[WetLink Penetrator 6.5mm (Low Compression)](https://bluerobotics.com/store/cables-connectors/penetrators/wlp-vp/)**: For passing cable into the enclosure.
- **Ethernet Switch**:
  - Must be installed in the BlueROV2. See [Ethernet Switch Installation Guide](https://bluerobotics.com/learn/ethernet-switch-installation-guide-for-the-bluerov2/).

______________________________________________________________________

## 1. Prepare the Connectors

**Testing the Sonar 3D-15 Separately**

If the I/O Interface board is attached, the Sonar 3D-15 can be tested directly using an Ethernet cable and a power supply. If you wish to test the device on its own before integration, follow the general Quickstart tutorial, available here: [Quickstart](https://docs.waterlinked.com/sonar-3d/sonar-3d-15-quickstart/).

**Connecting to the BlueROV2**

To connect the Sonar 3D-15 to the BlueROV2, you have to attach connectors to each of the wires from the Sonar 3D-15. You have to make the final cable assembly resemble the images below - with the cable towards the Sonar 3D-15 **on the left** and their JST connectors for the BlueROV2 **on the right**.

The installation procedure for the Sonar 3D-15 is very similar to the Water Linked DVL installation, which BlueRobotics has an excellent guide for. We recommend reviewing this guide before proceeding. It can be found here:

[DVL Installation Guide for BlueROV2](https://bluerobotics.com/learn/dvl-a50-integration/#installing-the-water-linked-dvl-extension)

For the remainder of this Sonar 3D-15 guide, we assume you are familiar with the BlueROV2 and its installation procedures.

______________________________________________________________________

To install the Sonar 3D-15 for the BlueROV2, perform the following procedure:

1. **Remove the I/O board**. Measure out the required length outside the ROV. Then cut the Sonar cable to that length plus approximately *30cm* for inside the ROV.

   After this step, the I/O board is no longer needed for normal operation. The cables from the Sonar 3D-15 are shown in the picture below.

   **Warning**

   The Sonar 3D-15 cable is permanently attached and non-replaceable inside the Sonar 3D-15 If you cut the cable too short you will either have to splice the cable with another cable, or order a new Sonar 3D-15. **Measure twice, cut once!**

1. **Assemble a waterproof WetLink 6.5 LC Penetrator** according to the BlueRobotics guide. It can be found here: *[WetLink Installation Guide from Blue Robotics](https://bluerobotics.com/learn/wetlink-penetrator-installation-guide/)*

1. **Identify the different cables** from the Sonar 3D-15. Make sure to correctly identify the different white signal cables. Differentiate between white/green *(RX+)* and white/orange *(TX+)*.

   | Sonar Cable Type | Sonar Cable Color |
   | ---------------- | ----------------- |
   | DC-              | Black             |
   | DC+              | Red               |
   | RX+              | Green/White       |
   | RX-              | Green             |
   | TX+              | Orange/White      |
   | TX-              | Orange            |

1. **Solder the spade connectors** onto the black and red power cables.

1. **Terminate a JST 4-pin connector** to the four remaining cables. The order is:

   | Pin Order | Wire Color   | Sonar Cable Type |
   | --------- | ------------ | ---------------- |
   | 1         | Green/White  | RX+              |
   | 2         | Orange/White | TX+              |
   | 3         | Green        | RX-              |
   | 4         | Orange       | TX-              |

   Make the cables from the Sonar 3D-15 look similar to the following:

1. **Install the WetLink Penetrator into the end cap** of the watertight enclosure. See the *Installing The Penetrator* chapter on Blue Robotics' DVL installation guide for proper penetrator installation: [DVL Installation Guide for BlueROV2](https://bluerobotics.com/learn/dvl-a50-integration/#installing-the-penetrator).

1. **Connect the JST connector** to the Ethernet Switch board on the BlueROV2. Use port 2, 3, or 4 for the JST connector, as port 5 and 1 are occupied.

1. **Connect the power spade connectors** of the Sonar 3D-15 cables to the power terminal blocks on the BlueROV2. Connect the black power wire to an available space on the terminal block with the other black wires. Connect the red power wire to and available space on the terminal block with the other red wires.

1. **Seal and waterproof** the connection and BlueROV2 by closing end cap of the watertight enclosure properly.

______________________________________________________________________

## 2. Mount the Sonar

Proper mounting is critical for accurate sonar performance.

### Recommended Mounting Procedure

1. **Prepare the Mount** If you haven't already, print or machine the mount.

   - [Download 3D step file](https://docs.waterlinked.com/sonar-3d/stp_files/sonar_mount_1.stp)

   **Note**

   Choose a material (like PETG or ABS) that can withstand the marine environment.

1. **Attach Sonar to Mount** Secure the Sonar 3D-15 to the mount using **4x M4 screws**.

   - Length = `5.0mm + Mount Thickness` (e.g., 8mm screws for a 3mm mount).

   **Warning**

   **Do not use screws that are too long.** They will penetrate the casing and permanently damage the sonar electronics.

1. **Attach Assembly to ROV** Mount the assembly to the **BlueROV2 Roof Rack**, preferably at the **front** to ensure a clear field of view.

   - Use **4x M4 screws, nuts, and washers**.

______________________________________________________________________

## 3. Configure Software & Network

### Step 1: Prepare the ROV

Power on the BlueROV2 and ensure it is connected to your computer.

- Follow the [BlueROV2 Software Setup](https://bluerobotics.com/learn/bluerov2-software-setup/) if needed.
- **Verify**: The Sonar 3D-15 should show a **green light**, indicating it is powered.

### Step 2: Install BlueOS Extension (Recommended)

The easiest way to connect is using the **Sonar 3D-15 extension**.

1. Open the [BlueOS extension manager](https://blueos.cloud/docs/latest/usage/advanced/#extensions-manager).
1. Search for and install **Sonar 3D-15 extension**.
1. Click the extension to open it. It will automatically detect the Sonar IP. Take note of the IP address displayed at the top of this screen as you will require this for Step 3 below

### Step 3: Configure Cockpit

We recommend using **Cockpit** for the best experience.

1. Open Cockpit and click the **collapse handle** on the left.
1. Click **Edit Interface**.
1. Drag an **IFrame** box onto your layout.
1. Click the **settings icon** for the IFrame.
1. **Enter the Sonar IP Address**:
   - Use the IP address displayed in the Extension (Step 2), e.g., `http://192.168.2.172`.
   - Press **Enter**.

### Step 4: Deploy & Validate

1. **Submerge**: Place the ROV in water.

1. **Enable Acoustics**: In the Sonar GUI (now visible in Cockpit), click the green **"Enable Acoustics"** button.

   **Warning**

   **Never enable acoustics in air.** Only enable when submerged to prevent overheating.

**Success!** You are now ready to use the Sonar 3D-15.

______________________________________________________________________

## Troubleshooting & Advanced

**How to find the IP Address Manually**

If the extension does not work, you can find the IP manually.

1. **Identify your computer's IP** on the BlueROV network (`ip a` on Linux, `ipconfig` on Windows).
1. **Scan the network** using `nmap`: `sh nmap -sn 192.168.2.*` *(Adjust the subnet to match your BlueROV network)*
1. **Try recognized IPs** in a browser until the Sonar GUI loads.
   - Common subnets: `192.168.2.x`
   - Fallback IP: `192.168.194.96` See [quickstart](https://docs.waterlinked.com/sonar-3d/sonar-3d-15-quickstart/index.md) for details.
