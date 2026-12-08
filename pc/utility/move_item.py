import pyautogui

def move_item(delay=0.05):
    pyautogui.keyDown("ctrl")
    pyautogui.sleep(delay)

    pyautogui.click()
    pyautogui.sleep(delay)

    pyautogui.keyUp("ctrl")
    pyautogui.sleep(delay)
