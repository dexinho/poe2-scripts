import pyautogui
import random
from utility.config import STARTING_POSITIONS
from utility.delay import sleep
from utility.mouse import move_to


def focus_game(mouse_pos=None):

    move_to(STARTING_POSITIONS["screen"]["top_left"], duration=0.2)
    sleep(0.05)
    pyautogui.rightClick()
    sleep(1, random_delay=False)
