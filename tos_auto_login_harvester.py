import cv2
import numpy as np
import subprocess
import time
import random
import sys
import os
import shutil
from datetime import datetime

# ==========================================
# Configuration
# ==========================================
TEMPLATE_X_BTNS = ['template_x_1.png', 'template_x_2.png', 'template_x_3.png', 'template_x_4.png']
TEMPLATE_CONFIRM_BTN = 'template_confirm.png'
TEMPLATE_ENTER_BTN = 'template_enter.png'
TEMPLATE_HOME_ANCHOR = 'template_home.png'
MATCH_THRESHOLD = 0.7 
PACKAGE_NAME = 'com.madhead.tos.zh'

def check_dependencies():
    print("Checking system dependencies...")
    if shutil.which("adb") is None:
        print("ERROR: 'adb' is not installed or not added to system PATH.")
        print("For Mac: run 'brew install android-platform-tools'")
        sys.exit(1)
    if shutil.which("scrcpy") is None:
        print("ERROR: 'scrcpy' is not installed or not added to system PATH.")
        print("For Mac: run 'brew install scrcpy'")
        sys.exit(1)
    print("Dependencies OK.")

def get_screen():
    # Capture the screen via ADB
    pipe = subprocess.Popen(['adb', 'exec-out', 'screencap', '-p'], stdout=subprocess.PIPE)
    image_bytes = pipe.stdout.read()
    if not image_bytes: return None
    return cv2.imdecode(np.frombuffer(image_bytes, np.uint8), cv2.IMREAD_COLOR)

def human_like_click(x, y, w, h):
    # Calculate random click point within the button with Gaussian offset
    center_x = x + (w / 2)
    center_y = y + (h / 2)
    offset_x = random.gauss(0, w * 0.08)
    offset_y = random.gauss(0, h * 0.08)
    click_x, click_y = int(center_x + offset_x), int(center_y + offset_y)
    
    date_str = datetime.now().strftime("%H:%M:%S")
    print(f"[{date_str}] Executing tap -> X: {click_x}, Y: {click_y}")
    subprocess.run(["adb", "shell", "input", "tap", str(click_x), str(click_y)])

def find_and_click(screen_img, template_path, template_name):
    template = cv2.imread(template_path, cv2.IMREAD_COLOR)
    if template is None: return False
    h, w = template.shape[:-1]
    res = cv2.matchTemplate(screen_img, template, cv2.TM_CCOEFF_NORMED)
    _, max_val, _, max_loc = cv2.minMaxLoc(res)
    if max_val >= MATCH_THRESHOLD:
        human_like_click(max_loc[0], max_loc[1], w, h)
        return True
    return False

def check_is_home(screen_img):
    template = cv2.imread(TEMPLATE_HOME_ANCHOR, cv2.IMREAD_COLOR)
    if template is None: return False
    res = cv2.matchTemplate(screen_img, template, cv2.TM_CCOEFF_NORMED)
    _, max_val, _, _ = cv2.minMaxLoc(res)
    return max_val >= MATCH_THRESHOLD

def close_scrcpy(proc):
    print("Closing scrcpy...")
    if proc:
        proc.terminate()
    # Ensure all scrcpy windows are force closed
    if os.name == 'nt':
        subprocess.run(['taskkill', '/F', '/IM', 'scrcpy.exe'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    else:
        subprocess.run(['pkill', 'scrcpy'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def close_game():
    print("Closing game...")
    subprocess.run(["adb", "shell", "am", "force-stop", PACKAGE_NAME])

def return_to_launcher():
    print("Returning to phone home screen...")
    subprocess.run(["adb", "shell", "input", "keyevent", "3"])

def open_game():
    print("Reopening game...")
    # Launch the app's default Activity via ADB monkey command
    subprocess.run(["adb", "shell", "monkey", "-p", PACKAGE_NAME, "-c", "android.intent.category.LAUNCHER", "1"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def restart_game_flow():
    print("Initiating restart mechanism: Screen unrecognized...")
    close_game()
    time.sleep(2)
    return_to_launcher()
    time.sleep(2)
    open_game()
    print("Waiting for game to start (15 seconds)...")
    time.sleep(15)

def main():
    print("Auto-login script started, checking environment...")
    check_dependencies()
    
    print("Opening scrcpy automatically...")
    # Automatically open scrcpy (create subprocess)
    scrcpy_process = subprocess.Popen(['scrcpy'])
    time.sleep(3) # Wait for scrcpy to start
    
    print("Performing initial screen check...")
    time.sleep(2) # Ensure screen is fully loaded and refreshed
    initial_screen = get_screen()
    if initial_screen is not None and check_is_home(initial_screen):
        print("Detected already at home screen initially, forcing close and restart game...")
        restart_game_flow()
    else:
        print("Initial state is not at home screen, starting normal detection...")
        
    home_detect_start_time = None
    last_recognized_time = time.time()
    STUCK_TIMEOUT = 60 # Set to restart game if no screen progress for 60 seconds
    
    try:
        while True:
            screen = get_screen()
            if screen is None: continue
                
            # Detect home screen and start 10-second timer
            if check_is_home(screen):
                last_recognized_time = time.time() # Update last recognized time
                if home_detect_start_time is None:
                    home_detect_start_time = time.time()
                    print("Home screen detected, starting timer...")
                else:
                    elapsed = time.time() - home_detect_start_time
                    print(f"Home screen detection ongoing... {elapsed:.1f} seconds elapsed")
                    if elapsed >= 10:
                        print("Home screen detected continuously for 10 seconds, preparing to close game and scrcpy.")
                        break
            else:
                if home_detect_start_time is not None:
                    print("Home screen detection interrupted, restarting timer.")
                home_detect_start_time = None
                
            # Perform actions
            action_taken = False
            if find_and_click(screen, TEMPLATE_CONFIRM_BTN, "Confirm"): 
                action_taken = True
            elif find_and_click(screen, TEMPLATE_ENTER_BTN, "Enter"): 
                action_taken = True
            else:
                for x_tmpl in TEMPLATE_X_BTNS:
                    if find_and_click(screen, x_tmpl, "X Button"): 
                        action_taken = True
                        break
            
            if action_taken:
                last_recognized_time = time.time() # Button clicked, game progressing, reset stuck timer
                time.sleep(1.5)
            else:
                # If home screen not detected and no buttons clicked beyond the set time, trigger restart
                elapsed_stuck = time.time() - last_recognized_time
                if elapsed_stuck > STUCK_TIMEOUT:
                    print(f"Failed to recognize home screen or any buttons for over {STUCK_TIMEOUT} seconds, executing restart flow!")
                    restart_game_flow()
                    last_recognized_time = time.time() # Reset timer after restart
                else:
                    time.sleep(1.5)
            
    except KeyboardInterrupt:
        print("Script manually interrupted.")
    
    # Clean up processes upon exit
    close_game()
    close_scrcpy(scrcpy_process)
    print("Process complete, script exiting, game and scrcpy fully closed.")
    sys.exit(0)

if __name__ == "__main__":
    main()