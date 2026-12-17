import pyautogui


def modifier_keys_up(ctrl=True, shift=True, alt=True):
    if ctrl:
        pyautogui.keyDown("ctrl")
        pyautogui.sleep(0.05)
        pyautogui.keyUp("ctrl")
        pyautogui.sleep(0.05)

    if shift:
        pyautogui.keyDown("shift")
        pyautogui.sleep(0.05)
        pyautogui.keyUp("shift")
        pyautogui.sleep(0.05)

    if alt:
        pyautogui.keyDown("alt")
        pyautogui.sleep(0.05)
        pyautogui.keyUp("alt")
        pyautogui.sleep(0.05)

    return True
