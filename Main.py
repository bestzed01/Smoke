import pyautogui
import webbrowser
import time

"""
Smoke v0.1
----------
# Inspired/assisted by mentor for structuring and cleanup
An automation experiment using Python + PyAutoGUI.
- Opens Google
- Searches for things in new tabs
- Clicks on fixed coordinates (temporary, to be replaced with image recognition)

To be improved later with image recognition instead of hard-coded coordinates.
"""


coors = [(766, 126), (690, 581), (686, 606)]


queries = ["Diamond pushups", "Ferrari sf90", "weather"]

# Step 1: Open Google in first tab
webbrowser.open("https://www.google.com/")
time.sleep(3)

# Step 2: First search
pyautogui.write("github", interval=0.1)
pyautogui.press("enter")
time.sleep(2)

# Step 3: Open new tabs, search queries, and click coordinates
for query, (x, y) in zip(queries, coors):
    pyautogui.hotkey("ctrl", "t")  # new tab
    time.sleep(5)
    pyautogui.write(query, interval=0.1)
    pyautogui.press("enter")
    pyautogui.moveTo(x, y, duration=0.5)
    pyautogui.click()
    time.sleep(5)

time.sleep(5)

webbrowser.open("https://github.com/bestzed01")

print("Done ✅")
