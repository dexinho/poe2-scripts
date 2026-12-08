import pyautogui, pyperclip, shlex, re
from utility.delay import sleep


def paste_regex(regex):
    pyperclip.copy(regex)
    with pyautogui.hold("ctrl"):
        sleep(0.02)
        pyautogui.press("f")
        sleep(0.02)

    with pyautogui.hold("ctrl"):
        sleep(0.02)
        pyautogui.press("v")
        sleep(0.02)

    pyautogui.press("enter")
    sleep(0.2)

    return True


def data_matches_regex(data, regex):
    patterns = shlex.split(regex)

    return all(re.search(pattern, data, re.IGNORECASE) for pattern in patterns)
