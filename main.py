
import pyautogui
import time

# Mouse movement settings
MOVE_DISTANCE = 100
INTERVAL = 1

print("Mouse Jiggler Started!")
print("Move your mouse to stop.")
print("Press CTRL + C to exit.")

# Get initial mouse position
last_position = pyautogui.position()

try:
    while True:
        # Check current mouse position
        current_position = pyautogui.position()

        # Stop if the user moves the mouse
        if current_position != last_position:
            print("Manual mouse movement detected!")
            print("Mouse Jiggler Stopped.")
            break

        # Move mouse right
        pyautogui.moveRel(MOVE_DISTANCE, 0, duration=0.3)

        time.sleep(0.3)

        # Move mouse back
        pyautogui.moveRel(-MOVE_DISTANCE, 0, duration=0.3)

        time.sleep(INTERVAL)

        # Update position
        last_position = pyautogui.position()

except KeyboardInterrupt:
    print("\nMouse Jiggler Exited.")

except pyautogui.FailSafeException:
    print("\nMouse Jiggler Stopped by failsafe.")
