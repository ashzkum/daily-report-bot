import os
import re
import time
from datetime import datetime

import pyautogui
import pyperclip

pyautogui.PAUSE = 0.5       # small delay after every action
pyautogui.FAILSAFE = True   # move mouse to top-left corner to stop the bot

# Date & time generated automatically at run time
now = datetime.now()
timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
date_str = now.strftime("%Y-%m-%d")

# Save both files next to this script
folder = os.path.dirname(os.path.abspath(__file__))
xlsx_path = os.path.join(folder, f"daily_report_{date_str}.xlsx")
shot_path = os.path.join(folder, f"daily_report_{date_str}.png")


def open_app(name):
    """Open an app from the Windows Start menu."""
    pyautogui.press('win')
    time.sleep(1.5)
    pyperclip.copy(name)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(1.5)
    pyautogui.press('enter')


print("Starting in 5 seconds... don't touch the mouse or keyboard!")
time.sleep(5)

# Step 1: Open Chrome
open_app('chrome')
time.sleep(4)

# Step 2: Go to the website
pyautogui.hotkey('ctrl', 't', interval=0.1)
time.sleep(1)
pyautogui.write('https://www.accuweather.com/en/in/chennai/206671/weather-forecast/206671', interval=0.02)
pyautogui.press('enter')
time.sleep(8)  # wait for the page to load

# Step 3: Copy the page text and pick out the temperature
pyperclip.copy("")  # clear clipboard so a failed copy is detected
pyautogui.hotkey('ctrl', 'a')
pyautogui.hotkey('ctrl', 'c')
time.sleep(1)
page_text = pyperclip.paste()

match = re.search(r'\d+\s*°', page_text)
if not page_text or not match:
    print("Could not read the temperature - page may not have loaded. Using N/A.")
    temperature = "N/A"
    comment = "Data not available today"
else:
    temperature = match.group(0)
    temp_value = int(re.search(r'\d+', temperature).group(0))
    if temp_value >= 35:
        comment = "Very hot - avoid outdoor activities at noon"
    elif temp_value >= 25:
        comment = "Good for outdoor activities"
    else:
        comment = "Cool and pleasant day"
print("Temperature:", temperature)

# Step 4: Open Excel and create a new workbook
open_app('excel')
time.sleep(8)  # Excel is slow to start
pyautogui.hotkey('ctrl', 'n')
time.sleep(3)

# Step 5: Header row, then the data row (paste so the ° symbol works)
pyautogui.write('Date & Time')
pyautogui.press('tab')
pyautogui.write('Fetched Data')
pyautogui.press('tab')
pyautogui.write('Comment')
pyautogui.press('enter')

pyautogui.write(timestamp)
pyautogui.press('tab')
pyperclip.copy(temperature)
pyautogui.hotkey('ctrl', 'v')
pyautogui.press('tab')
pyautogui.write(comment)
pyautogui.press('enter')
time.sleep(1)

# Step 6: Save the Excel file with today's date (YYYY-MM-DD)
pyautogui.press('f12')  # opens the Save As dialog
time.sleep(3)
pyperclip.copy(xlsx_path)
pyautogui.hotkey('ctrl', 'v')
pyautogui.press('enter')
time.sleep(3)

# Step 7: Screenshot of the final sheet
pyautogui.screenshot(shot_path)
print("Saved Excel     :", xlsx_path)
print("Saved screenshot:", shot_path)
print("Done!")