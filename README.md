TOS Auto Login Harvester

This is an auto-login script for Tower of Saviors (Android). It automatically opens the game, clicks through the announcements, stays on the home screen for 10 seconds, and then closes everything.


️ Prerequisites (Mac + Android)

You MUST use an Android phone. iPhone (iOS) is not supported.

Enable USB Debugging on your Android phone and connect it to your Mac via USB.

You need to install adb and scrcpy on your Mac. Open your Mac's Terminal and run:

brew install android-platform-tools scrcpy


(If you don't have Homebrew installed, install it first from https://brew.sh)

 How to Run (One-Click)

Download this entire folder to your Mac.

Open the folder.

Important for Mac users: You need to give the execution permission to the start script for the first time. Open Terminal, type chmod +x  (with a space at the end), drag and drop start_mac.command into the terminal, and press Enter.

Double-click the start_mac.command file.

The script will automatically create a virtual environment, install necessary packages (opencv-python, numpy), and launch the bot!

Required Files

Ensure you have all the template images in the same folder as the script:

template_x_1.png to template_x_4.png

template_confirm.png

template_enter.png

template_home.png

 How to Run Automatically Every Day at 10:00 PM (24/7 Setup)

To make this script run automatically at 22:00 (10:00 PM) every day without your manual intervention, please follow these steps on your Mac:

Step 1: Keep Your Mac and Phone Awake

For the script to trigger, your Mac must not be completely asleep, and your phone must stay connected.

Mac Settings: Go to System Settings -> Displays -> Advanced, and turn on "Prevent automatic sleeping when the display is off".
(Alternatively, you can download a free Mac app called Amphetamine from the App Store to easily keep your Mac awake 24/7).

Phone Connection: Keep your old Android phone plugged into your Mac via USB 24/7.

Step 2: Set Up the Mac Task Scheduler (Crontab)

Mac has a built-in scheduler called cron that can run our script at a specific time.

Open Terminal on your Mac.

Type the following command and press Enter to edit your scheduled tasks:

crontab -e


You will enter the vim editor. Press the i key on your keyboard to enter "Insert Mode" (you should see -- INSERT -- at the bottom).

Copy and paste the following line. IMPORTANT: Replace /path/to/your/folder with the actual path to where you saved these files.
(Tip: You can find the path by dragging the folder into the terminal)

0 22 * * * export PATH=$PATH:/opt/homebrew/bin:/usr/local/bin && cd /path/to/your/folder && ./start_mac.command > /tmp/tos_auto_login.log 2>&1


Explanation: 0 22 * * * means 22:00 (10:00 PM) every day.

Press the Esc key to exit Insert Mode.

Type :wq and press Enter to save and quit.

Step 3: Done!

You will see a message saying crontab: installing new crontab. Your Mac will now automatically execute the script every night at 10 PM.
(If you want to check the logs or if something went wrong, you can open Terminal and type cat /tmp/tos_auto_login.log)
