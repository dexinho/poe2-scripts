import pyautogui
from utility.config import FOLDER_PATHS, IMAGE_NAMES, REGIONS, STARTING_POSITIONS
from utility.locate_image import locate_image
from utility.mouse import move_to
from utility.delay import sleep


def locate_teleports_logo():
    teleports_logo = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["teleports"]["main"],
        image_name=IMAGE_NAMES["teleports"]["main"]["logo"],
        region=REGIONS["teleports"]["main"]["logo"],
    )

    if not teleports_logo:
        print("unable to locate teleports logo...")

    return teleports_logo


def locate_well_of_souls_teleport_button():
    well_of_souls_teleport_button = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["teleports"]["buttons"],
        image_name=IMAGE_NAMES["teleports"]["buttons"]["well_of_souls"],
        region=REGIONS["teleports"]["buttons"]["well_of_souls"],
        move_mouse=True,
    )

    return well_of_souls_teleport_button


def click_on_waypoint():
    move_to(STARTING_POSITIONS["teleports"]["buttons"]["waypoint"])
    pyautogui.click()
    sleep(0.5)

    return True


def teleport_to_well_of_souls():
    well_of_souls_teleport_button = locate_well_of_souls_teleport_button()
    if not well_of_souls_teleport_button:
        print("unable to locate well of souls teleport button")
        return None

    move_to(well_of_souls_teleport_button["position"], duration=0.2)
    pyautogui.click()
    sleep(1, random_delay=False)

    return well_of_souls_teleport_button
