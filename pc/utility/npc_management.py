import pyautogui
from utility.locate_image import locate_image
from utility.config import (
    IMAGE_NAMES,
    FOLDER_PATHS,
    REGIONS,
    STARTING_POSITIONS,
)


def open_npc(npc_name, npc_option):
    print(f"Opening {npc_name}'s {npc_option}...")
    pyautogui.keyDown("alt")
    pyautogui.sleep(0.02)
    pyautogui.moveTo(STARTING_POSITIONS["npcs"][npc_name]["position"])
    pyautogui.click()
    pyautogui.sleep(0.02)
    pyautogui.click()
    pyautogui.sleep(0.02)
    pyautogui.click()
    pyautogui.sleep(0.02)
    pyautogui.keyUp("alt")
    pyautogui.sleep(0.5)

    npc_logo_res = locate_image(
        region=REGIONS["npcs"][npc_name][npc_option]["logo"],
        folder_path=FOLDER_PATHS["assets"]["images"]["npcs"][npc_name][npc_option],
        image_name=IMAGE_NAMES["npcs"][npc_name][npc_option]["logo"],
    )

    if not npc_logo_res:
        print("unable to find npc logo...")
        return None

    return True


def select_npc_tab(tab_name):
    buyback_tab_image_res = locate_image(
        region=REGIONS["npcs"]["doryani"]["buy_or_sell_items"][tab_name],
        folder_path=FOLDER_PATHS["assets"]["images"]["npcs"]["doryani"][
            "buy_or_sell_items"
        ],
        image_name=IMAGE_NAMES["npcs"]["doryani"]["buy_or_sell_items"][tab_name],
        confidence=0.85,
    )

    if not buyback_tab_image_res:
        print("buyback tab not found...")
        return None

    pyautogui.moveTo(buyback_tab_image_res["position"])
    pyautogui.sleep(0.05)
    pyautogui.click()
    pyautogui.sleep(0.2)

    return True


def close_npc(npc_name, npc_option):

    npc_exit_button_res = locate_image(
        region=REGIONS["npcs"][npc_name][npc_option]["exit_button"],
        folder_path=FOLDER_PATHS["assets"]["images"]["npcs"][npc_name][npc_option],
        image_name=IMAGE_NAMES["npcs"][npc_name][npc_option]["exit_button"],
        confidence=0.85,
    )

    if not npc_exit_button_res:
        print("npc exit button not found...")
        return None

    pyautogui.moveTo(npc_exit_button_res["position"])
    pyautogui.sleep(0.05)
    pyautogui.click()
    pyautogui.sleep(0.2)

    npc_logo_res = locate_image(
        region=REGIONS["npcs"][npc_name][npc_option]["logo"],
        folder_path=FOLDER_PATHS["assets"]["images"]["npcs"][npc_name][npc_option],
        image_name=IMAGE_NAMES["npcs"][npc_name][npc_option]["logo"],
    )

    if npc_logo_res:
        print("npc not closed...")
        return None

    return True


# def is_tab_selected():
#     buyback_tab_selected_image_res = locate_image(
#         region=REGIONS["npcs"]["doryani"]["buy_or_sell_items"]["buyback_tab"],
#         folder_path=FOLDER_PATHS["assets"]["images"]["npcs"]["doryani"][
#             "buy_or_sell_items"
#         ],
#         image_name=IMAGE_NAMES["npcs"]["doryani"]["buy_or_sell_items"][
#             "buyback_tab_selected"
#         ],
#         confidence=0.85,
#     )

#     if not buyback_tab_selected_image_res:
#         print("buyback tab not selected")
#         return None
