import pyautogui
from utility.config import FOLDER_PATHS, IMAGE_NAMES, REGIONS
from utility.locate_image import locate_image


def join_hideout(owner_name=""):
    pyautogui.sleep(0.1)
    pyautogui.press("enter")
    pyautogui.sleep(0.1)
    pyautogui.typewrite(f"/hideout {owner_name}")
    pyautogui.sleep(0.1)
    pyautogui.press("enter")
    pyautogui.sleep(0.1)


def locate_hideout_edit_arrow(up=True, down=True):

    if up:
        edit_arrow_up = locate_image(
            folder_path=FOLDER_PATHS["assets"]["images"]["hideout"]["main"],
            image_name=IMAGE_NAMES["hideout"]["main"]["edit_arrow_up"],
            region=REGIONS["hideout"]["main"]["edit_arrow_up"],
        )

        if edit_arrow_up:
            return edit_arrow_up

    if down:
        edit_arrow_down = locate_image(
            folder_path=FOLDER_PATHS["assets"]["images"]["hideout"]["main"],
            image_name=IMAGE_NAMES["hideout"]["main"]["edit_arrow_down"],
            region=REGIONS["hideout"]["main"]["edit_arrow_down"],
        )
        
        if edit_arrow_down:
            return edit_arrow_down

    print('unable to locate hideout edit arrows')
    return None
