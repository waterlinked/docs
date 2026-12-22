# Software Updates

Keeping your Sonar 3D-15 up to date is highly recommended. You can update the software [automatically](#automatic-software-update) or [manually (offline)](#offline-software-update).

**Warning**

**Thermal protection is disabled during software upgrades.**\
Make sure the Sonar 3D-15 is submerged in water (or otherwise cooled) throughout the update to prevent overheating.

Allowing the sonar to shut down during upgrade might permanently damage the Sonar.

______________________________________________________________________

## Automatic Software Update

1. **Connect to the Internet**\
   Connect the Sonar 3D-15’s Ethernet interface (via the I/O card) to a network with internet access.

**Note**

If you are using a personal computer, you may need to bridge your computer’s network interfaces (e.g., Wi-Fi to Ethernet) so that the Sonar 3D-15 can reach the internet.

1. **Open the firmware upgrader**\
   In the Sonar GUI, navigate to **Settings → Go to sonar config → About → Firmware upgrade**, or go directly to http://\[IP_ADDRESS_OF_THE_SONAR\]:9000/#/ in your web browser.
1. **Check and Install**\
   The GUI automatically checks for new software versions. If an update is found, follow the on-screen instructions to install it.

______________________________________________________________________

## Offline Software Update

1. **Get Current Version and Chip ID**\
   In the Sonar GUI, select **Settings → Go to sonar config → About** to note the current software version and the **Chip ID**.

1. **Download the Update Package**\
   Visit the [update server](https://update.waterlinked.com/) to locate the correct `.wlup` file for your Sonar’s Chip ID. Confirm that the downloaded version is newer than your current version.

1. **Set System Time (If Needed)**\
   If you encounter an error (e.g., `Failed: Error upgrading: resize: non-zero exit code: exit status 1`), you must set the system time:

   - Open the Sonar GUI and select **Settings** → **Go to sonar config**
   - Under **Time** choose **use computer time** and click **save**.

1. **Upload the Update File**\
   Return to: http://\[IP_ADDRESS_OF_THE_SONAR\]:9000/#/ Select **Software upgrade**, choose **Manual upload**, and then upload the `.wlup` file.

1. **Complete the Upgrade**\
   Wait for the Sonar to finish applying the update. Keep it submerged to avoid overheating.\
   After completion, the Sonar 3D-15 will reboot with the new software version.

______________________________________________________________________

If you have any questions or run into issues, please consult the release notes and check out the [Sonar 3D-15 FAQ](https://docs.waterlinked.com/sonar-3d/sonar-3d-15-faq/index.md) or contact our support team.
