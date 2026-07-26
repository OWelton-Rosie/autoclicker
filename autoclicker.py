# Run with: 

# python3 -m venv venv
# source venv/bin/activate 
# python3 autoclicker.py

import pyautogui
import time
from pynput import keyboard
from datetime import datetime

clicking = False
running = True
right_click = False  # start with left-click mode
max_speed = False

# --- Speed setup ---
while True:
    print("\nSelect speed mode:")
    print("1. Custom CPS")
    print("2. Maximum speed (best effort)")

    choice = input("Choice (1/2): ").strip()

    if choice == "1":
        while True:
            try:
                cps = float(input("Enter clicks per second (CPS): "))
                if cps <= 0:
                    raise ValueError
                delay = 1 / cps
                break
            except ValueError:
                print("Please enter a positive number for CPS.")
        break

    elif choice == "2":
        max_speed = True
        cps = "Maximum"
        delay = 0
        break

    else:
        print("Please enter 1 or 2.")

def log(message):
    """Prints a nicely formatted log message with timestamp."""
    now = datetime.now().strftime("%H:%M:%S")
    print(f"[{now}] {message}")

def on_press(key):
    global clicking, running, right_click
    try:
        if key.char == "s":  # toggle clicking
            clicking = not clicking
            if clicking:
                log(
                    f"Clicking started ({'Right' if right_click else 'Left'}) "
                    f"at {'maximum speed' if max_speed else f'{cps} CPS'}"
                )
            else:
                log("Autoclicker paused")

        elif key.char == "r":  # toggle between left/right click
            right_click = not right_click
            log(f"Mode switched to: {'Right click' if right_click else 'Left click'}")

        elif key.char == "q":  # quit
            running = False
            log("Autoclicker stopped. Exiting program.")
            return False

    except AttributeError:
        pass

listener = keyboard.Listener(on_press=on_press)
listener.start()

log("Autoclicker ready")
print("Controls: [s] start/stop  |  [r] toggle left/right  |  [q] quit")

while running:
    if clicking:
        pyautogui.click(button="right" if right_click else "left")

        # Only sleep if we're in custom CPS mode
        if not max_speed:
            time.sleep(delay)
    else:
        # Sleep while idle to avoid wasting CPU
        time.sleep(0.05)