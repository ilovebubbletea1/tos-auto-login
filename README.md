# TOS Auto Login Harvester

> An automated daily login script for **Tower of Saviors (Android)**.

This script streamlines your daily gaming routine. It automatically opens the game, clicks through all daily announcements, stays on the home screen for 10 seconds to ensure rewards are claimed, and then cleanly closes the application.

---

## Prerequisites (Mac + Android)

Before you begin, ensure you have the following setup:

* **Android Device Only:** iPhone (iOS) is not supported.
* **USB Debugging:** Must be enabled on your Android phone and connected to your Mac via USB.
* **Mac Dependencies:** You need `adb` and `scrcpy` installed on your system.

Open your Terminal and run the following command to install the dependencies:
```bash
brew install android-platform-tools scrcpy
```
> **Note:** *If you don't have Homebrew installed, please get it first from [brew.sh](https://brew.sh/).*

---

## How to Run (Quick Start)

### 1. Setup the Project
Download this entire folder to your Mac. Ensure you have all the required template images in the **same folder** as the script:
- `template_x_1.png` to `template_x_4.png`
- `template_confirm.png`
- `template_enter.png`
- `template_home.png`

### 2. Grant Execution Permissions (First Time Only)
For Mac users, you must grant permission to the launch script.
1. Open **Terminal**.
2. Type `chmod +x ` *(Make sure there is a space at the end!)*
3. **Drag and drop** the `start_mac.command` file into the terminal.
4. Press **Enter**.

### 3. Launch the Bot
Simply **double-click** the `start_mac.command` file.
The script will automatically create a virtual environment, install the necessary Python packages (`opencv-python`, `numpy`), and launch the bot!

---

## 24/7 Automation Setup (Everyday at 10:00 PM)

Want the script to run completely hands-free every day at 22:00? Follow these steps to set up a Cron job on your Mac.

### Step 1: Keep Your Devices Awake
For the script to trigger automatically, your Mac must not be completely asleep, and your phone must stay connected.
* **Mac Settings:** Go to `System Settings` > `Displays` > `Advanced`, and toggle on "Prevent automatic sleeping when the display is off".
    * *(Alternative: Use the free [Amphetamine](https://apps.apple.com/us/app/amphetamine/id937984704?mt=12) app from the Mac App Store to keep your Mac awake 24/7).*
* **Phone Connection:** Keep your Android phone plugged into your Mac via USB 24/7.

### Step 2: Configure the Mac Task Scheduler (Crontab)
macOS has a built-in scheduler (`cron`) that can run our script at specific times.

1. Open **Terminal**.
2. Type the following command and press Enter to edit your scheduled tasks:
   ```bash
   crontab -e
   ```
3. You are now in the `vim` editor. Press the `i` key to enter **Insert Mode** *(you should see `-- INSERT --` at the bottom left)*.
4. **Copy and paste** the following line.
   > **IMPORTANT:** You MUST replace `/path/to/your/folder` with the actual path to where you saved the files. *(Tip: You can find the exact path by dragging the folder into the terminal).*

   ```bash
   0 22 * * * export PATH=$PATH:/opt/homebrew/bin:/usr/local/bin && cd /path/to/your/folder && ./start_mac.command > /tmp/tos_auto_login.log 2>&1
   ```
   *(Explanation: `0 22 * * *` tells the system to execute this at exactly 22:00 / 10:00 PM every day).*

5. Press the `Esc` key to exit Insert Mode.
6. Type `:wq` and press **Enter** to save and quit.

### Step 3: Verification
You should see a message saying `crontab: installing new crontab`.
**Done!** Your Mac will now automatically execute the script every night at 10 PM.

> **Troubleshooting & Logs:**
> If something goes wrong, or you just want to check the background status, open Terminal and view the log file by typing:
> ```bash
> cat /tmp/tos_auto_login.log
> ```
