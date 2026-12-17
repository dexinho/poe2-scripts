import random, pyautogui
from utility.config import (
    REGIONS,
    FOLDER_PATHS,
    IMAGE_NAMES,
    STARTING_POSITIONS,
    CURRENCY_SLAM_DATA,
)
from utility.main import start_poe2
from utility.locate_image import locate_image
from utility.errors import CraftCurrencyNotFound
from utility.stash_management import (
    locate_currency_in_currency_tab,
)
from utility.mouse import move_to
from utility.delay import sleep
from utility.move_item import move_item
from utility.item_data import get_copied_item_data
from utility.keyboard import modifier_keys_up
from utility.regex import paste_regex
from utility.wait_for import wait_for
from utility.inventory_management import (
    get_inventory_item_slot_position,
    from_inventory,
    locate_inventory_logo,
    open_inventory,
    get_inventory_empty_slots,
    count_inventory_items,
)
from utility.stash_management import (
    from_normal_tab,
    from_quad_tab,
    open_hideout_stash,
    open_stash_tab,
    locate_stash_logo,
    check_normal_tab_bottom_right_corner_empty,
    check_quad_tab_bottom_right_corner_empty,
    locate_normal_tab_empty_slots,
    close_stash
)
from utility.errors import (
    PoeCharacterNotActive,
    StashLogoNotLocated,
    InventoryLogoNotLocated,
)
from utility.main import shut_down

pyautogui.PAUSE = 0.001
CURRENCY_SLAM = {}
MAIN_LOOP_COUNT = 0


def get_craft_result():
    highlight_top_left_res = locate_image(
        region=REGIONS["stash"]["tabs"]["currency"]["middle_slot_top_left_area"],
        folder_path=FOLDER_PATHS["assets"]["images"]["stash"]["tabs"]["currency"],
        image_name=IMAGE_NAMES["stash"]["tabs"]["currency"][
            "middle_slot_top_left_highlight"
        ],
        move_mouse=False,
    )

    if highlight_top_left_res:
        return True

    return None


def handle_craft_currency_selection(currency_name):
    craft_currency_located = wait_for(
        locate_currency_in_currency_tab,
        currency_name,
        raise_error=CraftCurrencyNotFound,
        wait_attempt_threshold=5
    )

    if not craft_currency_located:
        print("craft currency not located, exiting script!")
        exit()

    offset_x = (10, 40)
    offset_y = (10, 40)

    move_to(
        craft_currency_located["position"],
        offset_x=offset_x,
        offset_y=offset_y,
        duration=0.1,
    )
    sleep(0.05)
    pyautogui.rightClick()
    sleep(0.05)

    return craft_currency_located


def locate_empty_middle_slot():
    image_res = image_res = locate_image(
        region=REGIONS["stash"]["tabs"]["currency"]["middle_slot_area"],
        folder_path=FOLDER_PATHS["assets"]["images"]["stash"]["tabs"]["currency"],
        image_name=IMAGE_NAMES["stash"]["tabs"]["currency"]["middle_slot_empty"],
        move_mouse=False,
    )

    return image_res


def move_randomly_in_middle_slot(step=2, box_size=1):
    left, top, right, bottom = STARTING_POSITIONS["stash"]["tabs"]["currency"][
        "middle_slot"
    ]
    
    middle_slot_offset_top = random.randint(35, 50)
    top += middle_slot_offset_top

    # Start from where the mouse currently is
    cur_x, cur_y = pyautogui.position()

    # Random step relative to the current position
    x = cur_x + random.randint(-step, step)
    y = cur_y + random.randint(-step, step)

    # Clamp the new point to the slot (also pulls it back in if the mouse started outside)
    x = min(max(x, left), right)
    y = min(max(y, top), bottom)

    # Tiny box around the point, still clamped to the slot
    random_position = (
        max(left, x - box_size),
        max(top, y - box_size),
        min(right, x + box_size),
        min(bottom, y + box_size),
    )

    move_to(position=random_position, fast=True)

    return random_position


def handle_craft_click():
    pyautogui.click()
    sleep(CURRENCY_SLAM["craft_click_delay"])


def handle_craft_currencies_tab():
    for tab in CURRENCY_SLAM["stash"]["tabs"]["craft_currencies"]:
        if tab["is_empty"]:
            continue

        open_stash_tab(tab_index=tab["index"])

        if tab["type"] == "currency":
            for craft_target in CURRENCY_SLAM["craft_targets"]:
                currency_in_currency_tab = locate_currency_in_currency_tab(
                    currency_name=craft_target["craft_currency"]
                )
                if not currency_in_currency_tab:
                    return None

    return True


def craft_items(craft_target):
    CURRENCY_SLAM["random_pause_limit"] = random.randint(250, 500)
    CURRENCY_SLAM["random_pause_delay"] = random.uniform(0.1, 0.2)
    CURRENCY_SLAM["craft_currency_used_count_checkpoint"] = 5

    if craft_target["craft_currency"] in CURRENCY_SLAM["slow_craft_currencies"]:
        CURRENCY_SLAM["random_pause_limit"] = random.randint(100, 200)
        CURRENCY_SLAM["random_pause_delay"] = random.uniform(1, 2)
        CURRENCY_SLAM["craft_click_delay"] = random.uniform(0.2, 0.24)
        CURRENCY_SLAM["craft_currency_used_count_checkpoint"] = 1

    craft_click_delay = CURRENCY_SLAM["craft_click_delay"]
    tired_craft_click_delay = CURRENCY_SLAM["craft_click_delay"] * 2
    craft_currency = craft_target["craft_currency"]

    while True:
        CURRENCY_SLAM["random_tiny_mouse_movement"] = random.randint(2, 6)
        CURRENCY_SLAM["random_craft_flag"] = random.randint(2, 3)
        print(craft_target['total_items_crafted'])

        if craft_target['total_items_crafted'] >= CURRENCY_SLAM["items_in_inventory_count"]:
            print("items in inventory crafted...")
            modifier_keys_up()
            return True

        empty_middle_slot = locate_empty_middle_slot()

        if not empty_middle_slot:
            move_to(
                position=STARTING_POSITIONS["stash"]["tabs"]["currency"]["middle_slot"]
            )
            move_item()

        if craft_target["craft_currency_used_count"] % CURRENCY_SLAM["random_craft_flag"] == 0:
            move_to(
                STARTING_POSITIONS["stash"]["tabs"]["currency"][
                    "middle_slot_right_side"
                ],
                duration=0.2,
            )  # more randomness

        inventory_item_slot_position = get_inventory_item_slot_position(
            inventory_number=craft_target['total_items_crafted'],
            item_size=CURRENCY_SLAM["item_size"],
        )
        move_to(inventory_item_slot_position, duration=0.2)

        craft_item_data_before_using_crafting_currency = get_copied_item_data()
        move_item()

        if craft_target["craft_currency_used_count"] % CURRENCY_SLAM["random_craft_flag"] == 0:
            move_to(
                STARTING_POSITIONS["stash"]["tabs"]["currency"][
                    "middle_slot_left_side"
                ],
                duration=0.2,
            )  # more randomness
        handle_craft_currency_selection(currency_name=craft_currency)
        move_to(
            position=STARTING_POSITIONS["stash"]["tabs"]["currency"]["middle_slot"],
        )
        paste_regex(regex=craft_target["regex"])
        print("regex:", craft_target["regex"])

        pyautogui.keyDown("shift")
        sleep(CURRENCY_SLAM["craft_click_delay"])
        CURRENCY_SLAM["is_craft_started"] = False

        while True:

            craft_result_matching_regex = None

            if (
                craft_target["craft_currency_used_count"]
                % CURRENCY_SLAM["craft_currency_used_count_checkpoint"]
                == 0
            ):
                craft_result_matching_regex = get_craft_result()

            if craft_target["craft_currency_used_count"] >= CURRENCY_SLAM['max_craft_currency_available']:
                print("chaos orb limit reached....")
                return True

            if (
                craft_target["craft_currency_used_count"] > 0
                and craft_target["craft_currency_used_count"] % CURRENCY_SLAM["craft_tired_threshold"]
                == 0
            ):
                CURRENCY_SLAM["craft_click_delay"] = tired_craft_click_delay

            if craft_result_matching_regex:
                sleep(0.1)
                pyautogui.keyUp("shift")
                sleep(0.05)
                move_item()

                craft_target['total_items_crafted'] += 1
                break

            if not CURRENCY_SLAM["is_craft_started"]:
                handle_craft_click()
                craft_target["craft_currency_used_count"] += 1
                item_data_after_using_crafting_currency = get_copied_item_data()
                
                if (
                    item_data_after_using_crafting_currency
                    != craft_item_data_before_using_crafting_currency
                ):
                    CURRENCY_SLAM["is_craft_started"] = True
                    continue

                handle_craft_currency_selection(craft_currency)
                if (
                    craft_target["craft_currency_used_count"]
                    % CURRENCY_SLAM["random_tiny_mouse_movement"]
                    == 0
                    or craft_target['total_items_crafted'] % CURRENCY_SLAM["random_craft_flag"] == 0
                ):
                    move_to(
                        STARTING_POSITIONS["stash"]["tabs"]["currency"][
                            "middle_slot_left_side"
                        ],
                        duration=0.2,
                    )  # more randomness

                print(STARTING_POSITIONS["stash"]["tabs"]["currency"])
                print(type("middle_slot"))
                print("middle_slot" in STARTING_POSITIONS["stash"]["tabs"]["currency"])
                move_to(
                    position=STARTING_POSITIONS["stash"]["tabs"]["currency"][
                        "middle_slot"
                    ],
                )
                paste_regex(regex=craft_target["regex"])

            if craft_target["craft_currency_used_count"] % CURRENCY_SLAM["random_craft_flag"] == 0:
                move_randomly_in_middle_slot()
            handle_craft_click()

            craft_target["craft_currency_used_count"] += 1

            if craft_target["craft_currency_used_count"] % CURRENCY_SLAM["craft_pause_threshold"] == 0:
                break_duration = random.randint(300, 600)
                print(f"taking break for {break_duration} seconds")
                sleep(break_duration)
                CURRENCY_SLAM["craft_click_delay"] = craft_click_delay

            if craft_target["craft_currency_used_count"] % CURRENCY_SLAM["random_pause_limit"] == 0:
                sleep(CURRENCY_SLAM["random_pause_delay"])
                pyautogui.rightClick()
                sleep(CURRENCY_SLAM["random_pause_delay"])
                move_item()
                sleep(CURRENCY_SLAM["random_pause_delay"])
                break

def update_total_items_crafted():
    CURRENCY_SLAM['total_items_crafted'] += CURRENCY_SLAM['craft_targets'][0]['total_items_crafted']
    for craft_target in CURRENCY_SLAM['craft_targets']:
        craft_target['total_items_crafted'] = 0
        
    return True

def handle_finished_items():
    are_items_moved = False
    moving_items_attempted = False
    for tab in CURRENCY_SLAM["stash"]["tabs"]["finished_items"]:
        if tab["is_full"]:
            continue

        empty_inventory_slots = get_inventory_empty_slots(full_inventory=True)
        if empty_inventory_slots:
            return True

        open_stash_tab(tab_index=tab["index"])

        from_inventory(
            item_size=CURRENCY_SLAM["item_size"],
            max_items_to_move=CURRENCY_SLAM["items_in_inventory_count"],
        )
        moving_items_attempted = True

        if tab["type"] == "normal":
            normal_tab_bottom_right_corner_empty = (
                check_normal_tab_bottom_right_corner_empty()
            )
            if not normal_tab_bottom_right_corner_empty:
                tab["is_full"] = True
                continue
            are_items_moved = True

        if tab["type"] == "quad":
            quad_tab_bottom_right_corner_empty = (
                check_quad_tab_bottom_right_corner_empty()
            )
            if not quad_tab_bottom_right_corner_empty:
                tab["is_full"] = True
                continue
            are_items_moved = True

        if are_items_moved:
            return True

    if not are_items_moved and moving_items_attempted:
        print("no space in finished items tab!")
        return None

    CURRENCY_SLAM["items_in_inventory_count"] = 0
    return True


def handle_blank_items():
    stash_logo = locate_stash_logo()
    if not stash_logo:
        open_hideout_stash()
        wait_for(locate_stash_logo, raise_error=StashLogoNotLocated)

    remaining_items_to_move = min(
        CURRENCY_SLAM["max_items_in_inventory"],
        CURRENCY_SLAM["max_items_to_craft"] - CURRENCY_SLAM["total_items_crafted"],
    )
    CURRENCY_SLAM["items_in_inventory_count"] = 0

    for tab in CURRENCY_SLAM["stash"]["tabs"]["blank_items"]:
        if tab["items"] <= 0:
            continue

        open_stash_tab(tab_index=tab["index"])

        normal_tab_empty_slots = locate_normal_tab_empty_slots(full_stash=True)
        if normal_tab_empty_slots:
            tab["is_empty"] = True
            continue

        if tab["type"] == "normal":
            items_to_move = min(tab["items"], remaining_items_to_move)
            from_normal_tab(
                item_size=CURRENCY_SLAM["item_size"],
                max_items_to_move=items_to_move,
                starting_slot=tab["moved"],
            )
            tab["items"] -= items_to_move
            tab["moved"] += items_to_move

        if tab["type"] == "quad":
            items_to_move = min(tab["items"], remaining_items_to_move)
            from_quad_tab(
                item_size=CURRENCY_SLAM["item_size"],
                max_items_to_move=items_to_move,
                starting_slot=tab["moved"],
            )

            tab["items"] -= items_to_move
            tab["moved"] += items_to_move

        CURRENCY_SLAM["items_in_inventory_count"] = count_inventory_items(
            CURRENCY_SLAM["item_size"]
        )
        remaining_items_to_move -= CURRENCY_SLAM["items_in_inventory_count"]

        print("remaining_items_to_move", remaining_items_to_move)

        if remaining_items_to_move <= 0:
            print("blank items moved!")
            return True

    if CURRENCY_SLAM["items_in_inventory_count"] > 0:
        return True

    return None


def currency_slam():

    try:
        global CURRENCY_SLAM, MAIN_LOOP_COUNT
        for i, CURRENCY_SLAM in enumerate(CURRENCY_SLAM_DATA):
            if i < MAIN_LOOP_COUNT:
                continue

            for _ in range(CURRENCY_SLAM["items_currency_slam_attempts"]):
                # handle_blank_items()
                # handle_craft_currencies_tab()
                CURRENCY_SLAM['items_in_inventory_count'] = 2
                for craft_target in CURRENCY_SLAM["craft_targets"]:
                    craft_items_done = craft_items(craft_target=craft_target)
                    if not craft_items_done:
                        handle_finished_items()
                        close_stash()
                        print('done crafting')
                        return True
                        
                    CURRENCY_SLAM["craft_targets_index"] += 1
                
                modifier_keys_up()
                # shut_down()
                exit()
                # we need to fix scripts being done when max items to craft are reached
                
                handle_finished_items()
                update_total_items_crafted()
                
                if CURRENCY_SLAM['total_items_crafted'] >= CURRENCY_SLAM['max_items_to_craft']:
                    close_stash()
                    return True
                
    except pyautogui.FailSafeException:
        modifier_keys_up()

    except PoeCharacterNotActive:
        start_poe2()
        open_hideout_stash(is_open_check=True)
        open_stash_tab(tab_index=0)

    except CraftCurrencyNotFound:
        open_hideout_stash()
        sleep(1)
        open_stash_tab(tab_index=0)
        sleep(1)
        craft_targets_index = CURRENCY_SLAM["craft_targets_index"]
        currency_in_currency_tab = locate_currency_in_currency_tab(
            currency_name=CURRENCY_SLAM["craft_targets"][craft_targets_index][
                "craft_currency"
            ]
        )

        if not currency_in_currency_tab:
            print("no more crafting currency, exiting script!")
            exit()

        return currency_slam()

    except StashLogoNotLocated:
        open_hideout_stash()
        sleep(2, random_delay=False)

        stash_logo = locate_stash_logo()
        if not stash_logo:
            print("unable to locate stash logo, exiting script!")
            exit()

        return currency_slam()

    except InventoryLogoNotLocated:
        open_inventory()
        sleep(1, random_delay=False)

        inventory_logo = locate_inventory_logo()
        if not inventory_logo:
            print("unable to locate inventory logo, exiting script!")
            exit()

        return currency_slam()
    
    finally:
        modifier_keys_up()


# highlight_text = "(4[7-9]|50).*spirit"
# highlight_text = "(4[7-9]|50).*spirit|3.*spell skills"
# highlight_text = "(4[7-9]|50).*spirit|3.*spell skills|2[5-8].*cast.*ed"
# highlight_text = "(4[7-9]|50).*spirit|3.*minion skills"
# highlight_text = "3.*spe.*lls"
# highlight_text = "3.*pro.*lls"
# highlight_text = "3 to level of all (proj.*|melee.*)lls"
# highlight_text = "4.*spe.*ls|4.*mel.*ls|4.*min.*ls"
# highlight_text = "(4[7-9]|50).*rit|[7-8]%.*max.*mana|4[0-5]%.*sp.*age|4.*spell.*lls"
# highlight_text = "3 to level of all spell skills"
# highlight_text = "(4[7-9]|50).*rit|3.*(mel|pro).*lls|3[5-9].*inc.*crit.*nus"
# highlight_text = "(4[7-9]|50).*rit|3.*pro.*lls|3[5-9].*inc.*crit.*nus"
# highlight_text = "(4[7-9]|50).*spirit|3[5-9].*inc.*crit.*nus"
# highlight_text = "3[1-8].*spirit"
# highlight_text = "4.*minion skills"
# highlight_text = "3[5-9].*inc.*crit|6[1-5].*spirit|3[5-8].*spirit"
# highlight_text = "18([0-9]).*max.*mana|[7-8]%.*max.*mana|(4[7-9]|50).*spirit|3.*spell skills"
# highlight_text = "1(6[5-9]|[7-8][0-9]).*max.*mana|[7-8]%.*max.*mana|(4[7-9]|50).*spirit|3.*spell skills"
# highlight_text = "(4[7-9]|50).*rit|3.*(mel|min|spe|pro).*skills|3[5-9].*inc.*crit.*nus"
highlight_text = "120 to"
# highlight_text = "\-((2.00)|2|1.99) seconds"
# highlight_text = "39\%.*crit"
# highlight_text = "\+50.*spirit"
# highlight_text = "2[4-7].*cha.*res|(3[8-9]|4[0-3]).*armour.*elemental"
# highlight_text = "\+5% to critical hit chance"
# highlight_text = "17[0-9].*phy.*dam|5.*mel.*lls|((4.4[2-9]|4.[5-9][0-9])|\+5\%).*to.*ch"
# highlight_text = "adds (3[7-9]|4[0-9]|5[0-5]).*phy.*dam|17[0-9].*phy.*dam"
# highlight_text = "(17[5-9]|18[0-9]|19[0-9]200) to acc|17[0-9].*phy.*dam"
# highlight_text = "17[0-9].*phy.*dam"
# highlight_text_minion = "3.*spell skills|3.*minion skills"
# highlight_text_minion = "1(6[5-9]|[7-8][0-9]).*max.*mana|[7-8]%.*max.*mana|(4[7-9]|50).*spirit|3.*spell skills|3.*minion skills"

# currency_slam()
# from_stash_normal_tab(starting_slot=8, max_items_to_move=8, item_size=(2, 2))
# sleep(1)
# from_inventory(starting_slot=0, max_items_to_move=8, item_size=(2, 2))
# shut_down()

# fix max_items_to_craft as it keeps on crafting even if max is reached