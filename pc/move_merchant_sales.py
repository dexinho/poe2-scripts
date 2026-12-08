import pyautogui
from utility.focus_game import focus_game
from utility.config import STARTING_POSITIONS
from utility.stash_management import open_hideout_stash
from utility.inventory_management import from_inventory
from utility.wait_for import wait_for

pyautogui.PAUSE = 0.001


def open_merchant_earnings():
    pyautogui.moveTo(STARTING_POSITIONS["npcs"]["ange"]["position"])
    pyautogui.sleep(0.05)
    pyautogui.keyDown("ctrl")
    pyautogui.sleep(0.05)
    pyautogui.keyDown("alt")
    pyautogui.sleep(0.05)
    pyautogui.click()
    pyautogui.sleep(0.05)
    pyautogui.keyUp("ctrl")
    pyautogui.sleep(0.05)
    pyautogui.keyUp("alt")
    pyautogui.sleep(0.5)


def collect_earnings():
    pyautogui.moveTo(
        STARTING_POSITIONS["npcs"]["ange"]["merchant"]['selling']["first_slot"]
    )
    pyautogui.sleep(0.05)
    pyautogui.keyDown("ctrl")
    pyautogui.sleep(0.5)
    pyautogui.rightClick()
    pyautogui.sleep(0.05)
    pyautogui.keyUp("ctrl")
    pyautogui.sleep(0.5)


def move_merchant_sales():
    focus_game()
    while True:
        pyautogui.sleep(600)

        for _ in range(10):
            open_merchant_earnings()
            collect_earnings()
            pyautogui.press("esc")
            pyautogui.sleep(0.5)
            wait_for(open_hideout_stash)
            from_inventory(full_inv_at_once=True)


move_merchant_sales()
