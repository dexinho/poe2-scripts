import pyautogui
import re
from utility.main import locate_character_active
from utility.text_from_image import read_text_from_image
from utility.hideout_management import join_hideout
from utility.wait_for import wait_for
from utility.focus_game import focus_game
from utility.inventory_management import from_inventory
from utility.stash_management import (
    open_hideout_stash,
    locate_currency_in_currency_tab,
    from_currency_tab,
    close_stash,
)
from utility.npc_management import open_npc, select_npc_tab, close_npc
from utility.config import (
    REGIONS,
    FOLDER_PATHS,
    IMAGE_NAMES,
    STARTING_POSITIONS,
    PIXEL_SIZES,
)

pyautogui.PAUSE = 0.001


def from_npc(
    current_row=0, current_col=0, max_shop_rows=11, max_shop_cols=5, gold_target=77000
):

    pyautogui.keyDown("ctrl")
    for i in range(current_row, max_shop_cols):
        for j in range(current_col, max_shop_rows):
            pyautogui.moveTo(
                STARTING_POSITIONS["npcs"]["doryani"]["buy_or_sell"]["first_slot"][0]
                + PIXEL_SIZES["npcs"]["doryani"]["buy_or_sell"]["slot"][0] * i,
                STARTING_POSITIONS["npcs"]["doryani"]["buy_or_sell"]["first_slot"][1]
                + PIXEL_SIZES["npcs"]["doryani"]["buy_or_sell"]["slot"][1] * j,
            )

            pyautogui.sleep(0.08)
            item_gold_value = get_item_gold_value(slot_row=i, slot_col=j)

            if item_gold_value:
                item_gold_value = int(item_gold_value)
            else:
                print("unable to detect value")
                # exit()
                continue

            if item_gold_value < gold_target:
                pyautogui.click()
                pyautogui.sleep(0.02)

    pyautogui.keyUp("ctrl")

    return True


def get_item_gold_value(slot_row, slot_col):

    first_slot_x = STARTING_POSITIONS["npcs"]["doryani"]["buy_or_sell"]["first_slot"][0]
    first_slot_y = STARTING_POSITIONS["npcs"]["doryani"]["buy_or_sell"]["first_slot"][1]

    offset_x = PIXEL_SIZES["npcs"]["doryani"]["buy_or_sell"]["slot"][0] * slot_row
    offset_y = PIXEL_SIZES["npcs"]["doryani"]["buy_or_sell"]["slot"][1] * slot_col

    current_slot_x = first_slot_x + offset_x
    current_slot_y = first_slot_y + offset_y

    gold_value_offset_x = -10
    gold_value_offset_y = -65

    gold_value_pixel_width = 80
    gold_value_pixel_height = 40

    region = (
        current_slot_x + gold_value_offset_x,
        current_slot_y + gold_value_offset_y,
        gold_value_pixel_width,
        gold_value_pixel_height,
    )

    text = read_text_from_image(region=region)

    print(text)
    print(region)

    if not text:
        return None

    numbers = re.sub(r"\D", "", text)
    if not numbers:
        return None

    try:
        return int(numbers)
    except (ValueError, TypeError):
        return None


def take_currency_from_currency_tab(
    currency_name,
    stack_quantity=60,
):
    location_res = locate_currency_in_currency_tab(
        currency_name=currency_name, by_image=True, by_text=False
    )

    if not location_res:
        print("unable to find omen of bartering")
        return None

    pyautogui.moveTo(location_res["position"])
    pyautogui.sleep(0.05)

    if stack_quantity == 60:
        with pyautogui.hold("ctrl"):
            pyautogui.sleep(0.05)
            pyautogui.rightClick()
            pyautogui.sleep(0.05)

        return True

    for _ in range(stack_quantity):
        with pyautogui.hold("ctrl"):
            pyautogui.sleep(0.1)
            pyautogui.click()

    return True


def activate_omen_of_bartering(quantity=6):
    quantity_counter = 0
    for i in range(12):
        for j in range(5):

            quantity_counter += 1
            if quantity_counter > quantity:
                return True

            pyautogui.moveTo(
                STARTING_POSITIONS["inventory"]["main"]["first_slot"][0]
                + PIXEL_SIZES["inventory"]["slot"][0] * i,
                STARTING_POSITIONS["inventory"]["main"]["first_slot"][1]
                + PIXEL_SIZES["inventory"]["slot"][1] * j,
            )
            pyautogui.sleep(0.02)
            pyautogui.rightClick()
            pyautogui.sleep(0.02)

    return True


def handle_hideout_change(hideout_owner_name=None):

    if hideout_owner_name:
        print(f"Changing hideout...")
        join_hideout(hideout_owner_name)
        pyautogui.sleep(2.5)
        wait_for(locate_character_active, wait_attempt_threshold=250, delay=0.1)
        join_hideout()
        pyautogui.sleep(2.5)
        wait_for(locate_character_active, wait_attempt_threshold=100, delay=0.1)


def return_currency_from_inv():
    from_inventory(currency_name="omen of bartering")
    from_inventory(currency_name="call of the shadows")


def gold_gamble():
    focus_game()
    gold_target = 77000
    omen_of_bartering_cycle_quantity = 6
    hideout_owner_name = "____iiii_____iiiii_____"
    while True:
        wait_for(open_hideout_stash)
        take_currency_from_currency_tab(
            currency_name="omen of bartering",
            stack_quantity=omen_of_bartering_cycle_quantity,
        )
        take_currency_from_currency_tab(currency_name="call_of_the_shadows")
        close_stash()
        open_npc(npc_name="doryani", npc_option="buy_or_sell_items")
        activate_omen_of_bartering()
        from_inventory(starting_slot=6)
        select_npc_tab(tab_name="buyback_tab")
        from_npc(gold_target=gold_target)
        close_npc(npc_name="doryani", npc_option="buy_or_sell_items")
        wait_for(open_hideout_stash)
        return_currency_from_inv()
        handle_hideout_change(hideout_owner_name=hideout_owner_name)


gold_gamble()
# pyautogui.sleep(1.5)
# gold_value = get_item_gold_value(3,3)
# print(gold_value)
# pyautogui.sleep(0.1)
