import pyautogui, pyperclip, re, os, random, json
from utility.inventory_management import (
    select_inventory_currency,
    get_inventory_item_slot_position,
)
from utility.text_from_image import read_text_from_image
from utility.hideout_management import locate_hideout_edit_arrow
from utility.teleports import (
    locate_teleports_logo,
    teleport_to_well_of_souls,
    click_on_waypoint,
)
from utility.stash_management import (
    close_stash,
    from_normal_tab,
    from_quad_tab,
    open_stash_tab,
    open_well_of_souls_stash,
    locate_stash_logo,
    locate_normal_tab_empty_slots,
    locate_currency_in_currency_tab,
    check_quad_tab_bottom_right_corner_empty,
    check_normal_tab_bottom_right_corner_empty,
    locate_well_of_souls_stash,
    open_hideout_stash,
)
from utility.inventory_management import (
    get_inventory_empty_slots,
    from_inventory,
    count_inventory_items,
    get_inventory_currencies_positions,
    close_inventory,
    open_inventory,
    locate_inventory_logo,
)
from utility.locate_image import locate_image
from utility.hideout_management import join_hideout
from utility.wait_for import wait_for
from utility.errors import (
    PoeCharacterNotActive,
    DesecrateOptionsNotLocated,
    DesecrateThirdOptionNotLocated,
    WellOfSoulsLogoNotLocated,
    WellOfSoulsAbyssSymbolButtonNotLocated,
    WellOfSoulsRevealButtonNotLocated,
    WellOfSoulsMountainTopLeftNotLocated,
    StashLogoNotLocated,
    HideoutEditArrowsNotLocated,
    TeleportsLogoNotLocated,
    WellOfSoulsStashNotLocated,
    InventoryLogoNotLocated,
)
from utility.delay import sleep
from utility.config import (
    REGIONS,
    FOLDER_PATHS,
    IMAGE_NAMES,
    STARTING_POSITIONS,
    CURRENCY_DATA,
    DESECRATE_DATA,
    HOTKEYS,
)
from utility.focus_game import focus_game
from utility.item_data import (
    get_copied_item_data,
    get_currency_stack_size,
    get_currency_name,
    get_item_class,
)
from utility.mouse import move_to
from utility.main import shut_down
from datetime import datetime

pyautogui.PAUSE = 0.002
DESECRATE = {}
MAIN_LOOP_COUNT = 0


def log_desecrate_options(options):
    log_file = os.path.join(
        os.path.dirname(__file__), "logs", DESECRATE["log_file_name"]
    )
    desecrated_options = []
    for option in options:
        desecrated_options.append(option["text"].replace("\n", " ").strip().lower())
    log_entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "item_type": DESECRATE["item_class"].lower(),
        "desecrate_currency": DESECRATE["desecrate_currency"],
        "options": desecrated_options,
    }

    try:
        os.makedirs(os.path.dirname(log_file), exist_ok=True)

        # load existing attempts; start fresh if the file is missing or empty
        attempts = []
        if os.path.exists(log_file) and os.path.getsize(log_file) > 0:
            with open(log_file, "r", encoding="utf-8") as f:
                attempts = json.load(f)

        attempts.append(log_entry)

        # write to a temp file first, then swap, so a crash can't corrupt the log
        tmp_file = log_file + ".tmp"
        with open(tmp_file, "w", encoding="utf-8") as f:
            json.dump(attempts, f, indent=4)
        os.replace(tmp_file, log_file)

    except json.JSONDecodeError:
        # existing file is corrupted: keep it as a backup and start a new log
        os.replace(log_file, log_file + ".corrupt")
        with open(log_file, "w", encoding="utf-8") as f:
            json.dump([log_entry], f, indent=4)

    except Exception as e:
        print(f"could not write desecrate log: {e}")


def locate_desecrated_third_option():
    desecrated_third_option = locate_image(
        region=REGIONS["crafts"]["desecrate"]["third_choice_bottom_part"],
        folder_path=FOLDER_PATHS["assets"]["images"]["crafts"]["desecrate"],
        image_name=IMAGE_NAMES["crafts"]["desecrate"]["third_choice_bottom_part"],
        confidence=0.9,
        move_mouse=False,
    )

    if not desecrated_third_option:
        print("desecrated third option not located...")

    return desecrated_third_option


def update_desecrate_currency():
    desecrate_currency = None

    for currency in DESECRATE["currencies"]["use"]:
        if currency["name"] == "preserved_collarbone":
            desecrate_currency = currency["name"]
        elif currency["name"] == "ancient_collarbone":
            desecrate_currency = currency["name"]
        elif currency["name"] == "preserved_rib":
            desecrate_currency = currency["name"]
        elif currency["name"] == "ancient_collarbone":
            desecrate_currency = currency["name"]
        elif currency["name"] == "preserved_jawbone":
            desecrate_currency = currency["name"]
        elif currency["name"] == "ancient_jawbone":
            desecrate_currency = currency["name"]

    DESECRATE["desecrate_currency"] = desecrate_currency


def update_item_class():
    item_position = STARTING_POSITIONS["inventory"]["main"]["first_slot"]
    move_to(item_position)
    copied_item_data = get_copied_item_data()
    item_class = get_item_class(copied_item_data=copied_item_data)

    if not item_class:
        return None

    DESECRATE["item_class"] = item_class
    print(item_class)
    return True


def locate_desecrate_options():
    options = []

    regions = [
        (380, 500, 500, 60),
        (380, 580, 500, 60),
        (380, 660, 500, 60),
    ]

    for region in regions:
        text = read_text_from_image(region=region)

        if len(text) == 0:
            continue

        options.append(
            {
                "region": region,
                "text": text,
            }
        )

    if len(options) == 3:
        return options

    print("3 desecrated options not located...")
    return None


def reroll_desecrate_mods():
    pyautogui.click()
    sleep(0.05)


def locate_locate_well_of_souls_mountain_left_to_stash():
    well_of_souls_mountain_left_to_stash = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["crafts"]["desecrate"],
        image_name=IMAGE_NAMES["crafts"]["desecrate"][
            "well_of_souls_mountain_left_to_stash"
        ],
        region=REGIONS["crafts"]["desecrate"]["well_of_souls_mountain_left_to_stash"],
        verbose=True,
    )  # top left area when standing on waypoint

    if not well_of_souls_mountain_left_to_stash:
        print("unable to locate well of souls mountain next to stash...")

    return well_of_souls_mountain_left_to_stash


def locate_well_of_souls_spiky_thin_mountain_middle_left():
    well_of_souls_spiky_thin_mountain_middle_left = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["crafts"]["desecrate"],
        image_name=IMAGE_NAMES["crafts"]["desecrate"][
            "well_of_souls_spiky_thin_mountain_middle_left"
        ],
        region=REGIONS["crafts"]["desecrate"][
            "well_of_souls_spiky_thin_mountain_middle_left"
        ],
        verbose=True,
    )  # top left area when standing on waypoint

    if not well_of_souls_spiky_thin_mountain_middle_left:
        print("unable to locate well of souls mountain top left...")

    return well_of_souls_spiky_thin_mountain_middle_left


def handle_desecrate_options(
    desecrate_options, desired_desecrate_mod, avoid_desecrate_mod=None
):
    desired_desecrate_mod_position = None
    avoid_desecrate_mod_position = None

    print(desecrate_options)

    if not desecrate_options:
        print("no desecrate options...")
        return None

    for desecrate_option in desecrate_options:

        print("des mods", desecrate_option)

        match_desired_desecrate_mod = re.search(
            desired_desecrate_mod,
            desecrate_option["text"],
            re.IGNORECASE,
        )

        if match_desired_desecrate_mod:
            x, y, width, height = desecrate_option["region"]

            desired_desecrate_mod_position = (
                x + width // 4,
                y + height // 4,
                x + width * 3 // 4,
                y + height * 3 // 4,
            )

            return {
                "desired_desecrate_mod": {
                    "found": True,
                    "position": desired_desecrate_mod_position,
                },
                "avoid_desecrate_mod": {
                    "found": None,
                    "position": None,
                },
            }

    if avoid_desecrate_mod:

        for desecrate_option in desecrate_options:

            match_avoid_desecrate_mod = re.search(
                avoid_desecrate_mod,
                desecrate_option["text"],
                re.IGNORECASE,
            )

            if match_avoid_desecrate_mod:
                x, y, width, height = desecrate_option["region"]

                avoid_desecrate_mod_position = (
                    x + width // 4,
                    y + height // 4,
                    x + width * 3 // 4,
                    y + height * 3 // 4,
                )

                break

    return {
        "desired_desecrate_mod": {
            "found": False,
            "position": None,
        },
        "avoid_desecrate_mod": {
            "found": avoid_desecrate_mod_position is not None,
            "position": avoid_desecrate_mod_position,
        },
    }


def locate_well_of_souls_logo(move_mouse=False):
    move_to(
        position=STARTING_POSITIONS["crafts"]["desecrate"]["well_of_souls_logo"],
        duration=0.1,
    )

    well_of_souls_logo = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["crafts"]["desecrate"],
        image_name=IMAGE_NAMES["crafts"]["desecrate"]["well_of_souls_logo"],
        region=REGIONS["crafts"]["desecrate"]["well_of_souls_logo"],
        confidence=0.9,
        move_mouse=move_mouse,
    )

    if not well_of_souls_logo:
        print("well of souls logo not located...")

    return well_of_souls_logo


def locate_well_of_souls_abyss_symbol_button(move_mouse=False):
    well_of_souls_abyss_symbol_button = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["crafts"]["desecrate"],
        image_name=IMAGE_NAMES["crafts"]["desecrate"][
            "well_of_souls_abyss_symbol_button"
        ],
        region=REGIONS["crafts"]["desecrate"]["well_of_souls_abyss_symbol_button"],
        confidence=0.9,
        move_mouse=move_mouse,
    )

    if not well_of_souls_abyss_symbol_button:
        print("well of souls abyss symbol button not located...")

    return well_of_souls_abyss_symbol_button


def locate_well_of_souls_x_button():
    well_of_souls_x_button = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["crafts"]["desecrate"],
        image_name=IMAGE_NAMES["crafts"]["desecrate"]["well_of_souls_x_button"],
        region=REGIONS["crafts"]["desecrate"]["well_of_souls_x_button"],
        confidence=0.9,
        move_mouse=False,
    )

    if not well_of_souls_x_button:
        print("well of souls x button not located...")

    return well_of_souls_x_button


def to_well_of_souls(desecrated_item_position=None):
    if desecrated_item_position:
        move_to(desecrated_item_position)
        sleep(0.04)

    with pyautogui.hold("ctrl"):
        sleep(0.04)
        pyautogui.click()
        sleep(0.04)

    return True


def select_desecrate_mod(
    desired_desecrate_mod_position=None, avoid_desecrate_mod_position=None
):
    x, y, width, height = REGIONS["crafts"]["desecrate"]["options_area"]
    third = height // 3

    if desired_desecrate_mod_position:
        move_to(desired_desecrate_mod_position)
        sleep(0.1)

    else:
        valid_thirds = [0, 1, 2]

        if avoid_desecrate_mod_position:
            avoid_y = avoid_desecrate_mod_position[1]
            avoid_modifier_position = min((avoid_y - y) // third, 2)

            valid_thirds.remove(avoid_modifier_position)

        roll = random.choice(valid_thirds)

        desecrate_mod_position_x = random.randint(x, x + width - 1)
        desecrate_mod_position_y = random.randint(
            y + roll * third,
            y + (roll + 1) * third - 1,
        )

        move_to(
            position=(
                desecrate_mod_position_x,
                desecrate_mod_position_y,
                desecrate_mod_position_x,
                desecrate_mod_position_y,
            ),
            duration=DESECRATE["mouse_movement_duration"],
        )

    sleep(0.04)
    pyautogui.click()
    sleep(0.04)

    return True


def click_well_of_souls_confirm_button():
    move_to(
        STARTING_POSITIONS["crafts"]["desecrate"]["well_of_souls_confirm_button"],
        duration=DESECRATE["mouse_movement_duration"],
    )
    pyautogui.click()
    sleep(0.04)

    return True


def move_item_from_well_of_souls():
    move_to(
        STARTING_POSITIONS["crafts"]["desecrate"]["well_of_souls_item_slot"],
        duration=DESECRATE["mouse_movement_duration"],
    )
    with pyautogui.hold("ctrl"):
        sleep(0.04)
        pyautogui.click()
        sleep(0.04)

    return True


def remove_sold_item_notification_popup():
    item_notification_popup = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["npcs"]["ange"]["merchant"][
            "selling"
        ],
        image_name=IMAGE_NAMES["npcs"]["ange"]["merchant"]["selling"][
            "item_sold_notification_x_button"
        ],
        region=REGIONS["npcs"]["ange"]["merchant"]["selling"][
            "item_sold_notification_x_button"
        ],
        confidence=0.8,
        move_mouse=False,
    )

    if item_notification_popup:
        move_to(
            item_notification_popup["position"],
            duration=DESECRATE["mouse_movement_duration"],
        )
        pyautogui.click()
        sleep(0.2)

        remove_sold_item_notification_popup()

    return None


def click_well_of_souls_abyss_symbol_button():

    well_of_souls_abyss_symbol_button = locate_well_of_souls_abyss_symbol_button()
    if not well_of_souls_abyss_symbol_button:
        return None

    move_to(
        well_of_souls_abyss_symbol_button["position"],
        duration=DESECRATE["mouse_movement_duration"],
    )
    pyautogui.click()
    sleep(0.1)

    return True


def move_from_well_of_souls_abyss_logo_to_stash():
    with pyautogui.hold(HOTKEYS["move_down"]):
        for _ in range(0, 150):
            well_of_souls_spiky_thin_mountain_middle_left = (
                locate_well_of_souls_spiky_thin_mountain_middle_left()
            )
            if well_of_souls_spiky_thin_mountain_middle_left:
                break

            sleep(0.1, random_delay=False)

    with pyautogui.hold(HOTKEYS["move_left"]):
        random_down_flag = random.randint(20, 25)
        for i in range(0, 200):
            well_of_souls_mountain_middle_left = (
                locate_locate_well_of_souls_mountain_left_to_stash()
            )
            if well_of_souls_mountain_middle_left:
                break

            if i > 0 and i % random_down_flag == 0:
                pyautogui.keyDown(HOTKEYS["move_down"][0])
                sleep(0.02, random_delay=False)
                pyautogui.keyUp(HOTKEYS["move_down"][0])
                sleep(0.02, random_delay=False)

            sleep(0.1, random_delay=False)

    return True


def move_from_stash_to_well_of_souls_abyss_symbol_button():
    print("entered from stash to well of souls fn")
    is_sprinting = False
    with pyautogui.hold(HOTKEYS["move_up"]):
        for _ in range(0, 50):
            well_of_souls_abyss_symbol_button = (
                locate_well_of_souls_abyss_symbol_button()
            )
            if well_of_souls_abyss_symbol_button:
                move_to(well_of_souls_abyss_symbol_button["position"])
                break

            if not is_sprinting:
                pyautogui.keyDown(HOTKEYS["dodge_roll"][0])
                is_sprinting = True

            sleep(0.04)

    pyautogui.keyUp(HOTKEYS["dodge_roll"][0])
    sleep(1, random_delay=False)

    return True


def close_well_of_souls():
    well_of_souls_x_button = locate_well_of_souls_x_button()
    if not well_of_souls_x_button:
        return None

    move_to(
        well_of_souls_x_button["position"],
        duration=DESECRATE["mouse_movement_duration"],
    )
    pyautogui.click()
    sleep(0.05)


def locate_well_of_souls_empty_item_slot():
    well_of_souls_empty_item_slot = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["crafts"]["desecrate"],
        image_name=IMAGE_NAMES["crafts"]["desecrate"]["well_of_souls_empty_item_slot"],
        region=REGIONS["crafts"]["desecrate"]["well_of_souls_empty_item_slot"],
        confidence=0.9,
        move_mouse=False,
    )

    if not well_of_souls_empty_item_slot:
        print("well of souls empty item slot not located...")

    return well_of_souls_empty_item_slot


def randomize_mouse_movement_before_reroll_button(desecrate_attempt_count):

    if desecrate_attempt_count % 2 == 0:
        move_to(
            STARTING_POSITIONS["crafts"]["desecrate"]["middle_of_desecrate_options"],
            duration=0.25,
        )

    elif desecrate_attempt_count % 3 == 0:
        move_to(
            STARTING_POSITIONS["crafts"]["desecrate"][
                "right_side_of_desecrate_options"
            ],
            duration=0.25,
        )
        pyautogui.click()

    else:
        move_to(
            STARTING_POSITIONS["crafts"]["desecrate"][
                "bottom_side_of_desecrate_options"
            ],
            duration=0.25,
        )
        pyautogui.click()

    if desecrate_attempt_count > 9 and desecrate_attempt_count <= 21:

        move_to(
            STARTING_POSITIONS["crafts"]["desecrate"]["left_side_of_reroll_button"],
            duration=0.25,
        )
        pyautogui.click()


def randomize_mouse_movement_after_reroll_buton(desecrate_attempt_count):

    move_to(
        STARTING_POSITIONS["crafts"]["desecrate"]["middle_of_desecrate_options"],
        duration=0.25,
    )

    random_movement_count = random.randint(1, 2)
    for _ in range(0, random_movement_count):
        move_to(
            STARTING_POSITIONS["crafts"]["desecrate"]["left_side_of_desecrate_options"],
            duration=0.25,
        )

    if desecrate_attempt_count % 2:
        move_to(
            STARTING_POSITIONS["crafts"]["desecrate"]["top_side_of_desecrate_options"],
            duration=0.25,
        )


def locate_well_of_souls_reveal_button():
    well_of_souls_reveal_button = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["crafts"]["desecrate"],
        image_name=IMAGE_NAMES["crafts"]["desecrate"]["well_of_souls_reveal_button"],
        region=REGIONS["crafts"]["desecrate"]["well_of_souls_reveal_button"],
        confidence=0.9,
        move_mouse=False,
    )

    if not well_of_souls_reveal_button:
        print("well of souls reveal button not located...")

    return well_of_souls_reveal_button


def click_well_of_souls_reveal_button():
    move_to(
        STARTING_POSITIONS["crafts"]["desecrate"]["well_of_souls_reveal_button"],
        duration=DESECRATE["mouse_movement_duration"],
    )
    pyautogui.click()
    sleep(0.05)

    return True


def activate_currencies(currencies):

    for currency in currencies:
        for currency_position in currency["inventory"]["positions"]:
            move_to(currency_position)
            pyautogui.rightClick()
            sleep(0.05)

    return True


def check_currencies_activate_stack_sizes():
    for currency in DESECRATE["currencies"]["activate"]:
        if currency["inventory"]["stack_size"] <= 0:
            print(f'{currency["name"]} stack size is 0')
            return None

    return True


def currencies_activate_used():
    for currency in DESECRATE["currencies"]["activate"]:
        currency["inventory"]["stack_size"] -= 1

    return True


def use_currencies_on_item(item_position):

    for currency in DESECRATE["currencies"]["use"]:
        currency_to_use = currency["name"]
        move_to(STARTING_POSITIONS["inventory"]["main"]["left_side_of_inventory"])
        currency_in_inventory = select_inventory_currency(
            currency_name=currency_to_use, move_mouse=False
        )
        if not currency_in_inventory:
            print(f'no more {currency["name"]} in inventory!')
            return None

        move_to(item_position, duration=0.01)
        pyautogui.click()
        sleep(0.04)

        currency["inventory"]["stack_size"] -= 1
        if currency["inventory"]["stack_size"] <= 0:
            print(f'no more {currency["name"]} in inventory!')
            return None

    return True


def handle_blank_items():
    remaining_items_to_move = min(
        DESECRATE["max_items_in_inventory"],
        DESECRATE["max_items_to_desecrate"] - DESECRATE["total_items_desecrated"],
    )
    DESECRATE["items_in_inventory_count"] = 0

    for tab in DESECRATE["stash"]["tabs"]["blank_items"]:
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
                item_size=DESECRATE["item_size"],
                max_items_to_move=items_to_move,
                starting_slot=tab["moved"],
            )
            tab["items"] -= items_to_move
            tab["moved"] += items_to_move

        if tab["type"] == "quad":
            items_to_move = min(tab["items"], remaining_items_to_move)
            from_quad_tab(
                item_size=DESECRATE["item_size"],
                max_items_to_move=items_to_move,
                starting_slot=tab["moved"],
            )

            tab["items"] -= items_to_move
            tab["moved"] += items_to_move

        DESECRATE["items_in_inventory_count"] = count_inventory_items(
            DESECRATE["item_size"]
        )
        remaining_items_to_move -= DESECRATE["items_in_inventory_count"]

        print("remaining_items_to_move", remaining_items_to_move)

        if remaining_items_to_move <= 0:
            print("blank items moved!")
            return True

    if DESECRATE["items_in_inventory_count"] > 0:
        return True

    return None


def handle_unused_currencies():
    for tab in DESECRATE["stash"]["tabs"]["craft_currencies"]:
        if tab["is_empty"]:
            continue

        empty_inventory_slots = get_inventory_empty_slots(full_inventory=True)
        if not empty_inventory_slots:
            open_stash_tab(tab_index=tab["index"])

            for currency in DESECRATE["currencies"]["use"]:
                from_inventory(currency_name=currency["name"], fast=False)
            for currency in DESECRATE["currencies"]["activate"]:
                from_inventory(currency_name=currency["name"], fast=False)

        empty_inventory_slots = get_inventory_empty_slots(full_inventory=True)

        if not empty_inventory_slots:
            print("no more space in stash")
            return None

    return True


def handle_finished_items():
    are_items_moved = False
    moving_items_attempted = False
    for tab in DESECRATE["stash"]["tabs"]["finished_items"]:
        if tab["is_full"]:
            continue

        empty_inventory_slots = get_inventory_empty_slots(full_inventory=True)
        if not empty_inventory_slots:
            open_stash_tab(tab_index=tab["index"])

            from_inventory(
                item_size=DESECRATE["item_size"],
                max_items_to_move=DESECRATE["items_in_inventory_count"],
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

    DESECRATE["items_in_inventory_count"] = 0
    return True


def move_currency_from_currency_tab(currency):
    currency["inventory"]["stack_size"] = 0
    currency_name = currency["name"]
    currency_stack_size = CURRENCY_DATA[currency_name]["stack_size"]
    max_craft_stack_size_in_inventory = DESECRATE[
        "max_craft_currency_stack_size_in_inventory"
    ]
    currency_in_tab = locate_currency_in_currency_tab(currency_name=currency_name)
    if not currency_in_tab:
        print(f"no more {currency['name']} in currency tab...")
        currency["stash"]["is_available"] = False
        return None

    move_to(currency_in_tab["position"], duration=0.1)

    item_data = get_copied_item_data()
    currency_stack_left = get_currency_stack_size(item_data)
    stacks_moved = 0
    stacks_to_move = max_craft_stack_size_in_inventory // currency_stack_size
    while stacks_moved < stacks_to_move:

        if currency_stack_left <= 0:
            currency["stash"]["is_available"] = False
            break

        with pyautogui.hold("ctrl"):
            pyautogui.click()
            sleep(0.1, random_delay=False)

        currency_stack_left -= currency_stack_size
        stacks_moved += 1

    return True


def check_inventory_craft_currencies_stack_size(currencies):
    for currency in currencies:
        print(currency["name"], currency["inventory"]["stack_size"])
        if currency["inventory"]["stack_size"] <= 0:
            print(f'{currency["name"]} is 0')
            return None

    return True


def get_crafting_currencies_from_currency_tab(currencies):
    for currency_to_use in currencies["use"]:
        currency_from_currency_tab = move_currency_from_currency_tab(
            currency=currency_to_use
        )
        if not currency_from_currency_tab:
            currency_to_use["stash"]["is_available"] = False

    for currency_to_activate in currencies["activate"]:
        currency_from_currency_tab = move_currency_from_currency_tab(
            currency=currency_to_activate
        )
        if not currency_from_currency_tab:
            currency_to_activate["stash"]["is_available"] = False

    return True


def handle_crafting_currencies():

    for tab in DESECRATE["stash"]["tabs"]["craft_currencies"]:
        if tab["is_empty"]:
            continue

        open_stash_tab(tab_index=tab["index"])
        get_crafting_currencies_from_currency_tab(currencies=DESECRATE["currencies"])

    update_inventory_craft_currencies_positions(
        currencies=DESECRATE["currencies"]["use"]
    )

    update_inventory_craft_currencies_positions(
        currencies=DESECRATE["currencies"]["activate"]
    )

    update_inventory_craft_currencies_stack_sizes(
        currencies=DESECRATE["currencies"]["use"]
    )

    update_inventory_craft_currencies_stack_sizes(
        currencies=DESECRATE["currencies"]["activate"]
    )

    print(DESECRATE["currencies"])
    inventory_currencies_use_stack_sizes = check_inventory_craft_currencies_stack_size(
        DESECRATE["currencies"]["use"]
    )

    if not inventory_currencies_use_stack_sizes:
        return None

    inventory_currencies_activate_stack_sizez = (
        check_inventory_craft_currencies_stack_size(DESECRATE["currencies"]["activate"])
    )
    if not inventory_currencies_activate_stack_sizez:
        return None

    print(inventory_currencies_use_stack_sizes)
    print(inventory_currencies_activate_stack_sizez)

    return True


def locate_well_of_souls_mountain_top_left():
    well_of_souls_mountain_top_left = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["crafts"]["desecrate"],
        image_name=IMAGE_NAMES["crafts"]["desecrate"][
            "well_of_souls_mountain_top_left"
        ],
        region=REGIONS["crafts"]["desecrate"]["well_of_souls_mountain_top_left"],
    )  # top left area when standing on waypoint

    if not well_of_souls_mountain_top_left:
        print("unable to locate well of souls mountain top left...")

    return well_of_souls_mountain_top_left


def from_hideout_to_well_of_souls():
    click_on_waypoint()
    wait_for(
        locate_teleports_logo,
        raise_error=TeleportsLogoNotLocated,
        wait_attempt_threshold=50,
    )
    teleport_to_well_of_souls()
    wait_for(
        locate_well_of_souls_mountain_top_left,
        raise_error=WellOfSoulsMountainTopLeftNotLocated,
    )

    print("teleported to well of souls succesfully!")

    return True


def open_well_of_souls_stash():
    well_of_souls_stash = wait_for(
        locate_well_of_souls_stash, raise_error=WellOfSoulsStashNotLocated
    )

    move_to(well_of_souls_stash["position"])
    pyautogui.click()
    sleep(0.04)
    wait_for(locate_stash_logo, raise_error=StashLogoNotLocated)

    return True


def handle_finished_items_and_unused_currencies():

    finished_items_handled = handle_finished_items()

    if not finished_items_handled:
        return None

    unused_currency_handled = handle_unused_currencies()

    if not unused_currency_handled:
        return None

    return True


def are_crafting_currencies_available_in_stash():
    for currency_to_use in DESECRATE["currencies"]["use"]:
        if not currency_to_use["stash"]["is_available"]:
            return None

    for currencies_to_activate in DESECRATE["currencies"]["activate"]:
        if not currencies_to_activate["stash"]["is_available"]:
            return None

    return True


def handle_blank_items_and_crafting_currencies():
    crafting_currencies_available = are_crafting_currencies_available_in_stash()
    if not crafting_currencies_available:
        print("crafting currencies not available!")
        return None

    inventory_logo = locate_inventory_logo()
    if not inventory_logo:
        open_inventory()
        wait_for(locate_inventory_logo, raise_error=InventoryLogoNotLocated)

    blank_items_handled = handle_blank_items()
    if not blank_items_handled:
        return None

    crafting_currencies_handled = handle_crafting_currencies()
    if not crafting_currencies_handled:
        return None

    return True


def reset_session_desecrate_count():
    DESECRATE["session_items_desecrated"] = 0
    DESECRATE["session_desecrate_attempt_count"] = 0

    return True


def update_process(location, activity):
    DESECRATE["process"]["location"] = location
    DESECRATE["process"]["activity"] = activity


def handle_desecrate_item_craft_cycle(item_position):
    while True:
        if (
            DESECRATE["session_desecrate_attempt_count"]
            >= DESECRATE["max_desecrate_attempts"]
        ):
            print("max desecrate attempts reached...")
            return True

        if (
            DESECRATE["session_desecrate_attempt_count"] > 0
            and DESECRATE["session_desecrate_attempt_count"]
            % DESECRATE["random_desecrate_attempt_pause"]
            == 0
        ):
            remove_sold_item_notification_popup()
            close_well_of_souls()
            move_to(STARTING_POSITIONS["screen"]["top"], duration=0.1)
            wait_for(
                locate_well_of_souls_abyss_symbol_button,
                raise_error=WellOfSoulsAbyssSymbolButtonNotLocated,
            )
            sleep(1)
            click_well_of_souls_abyss_symbol_button()
            wait_for(
                locate_well_of_souls_logo,
                raise_error=WellOfSoulsLogoNotLocated,
            )
            sleep(1)
        if not DESECRATE["reroll_desecrate_mods_available"]:
            remove_sold_item_notification_popup()
            desecrate_options = wait_for(locate_desecrate_options)
            desecrate_options = handle_desecrate_options(
                desecrate_options=desecrate_options,
                desired_desecrate_mod=DESECRATE["modifier"]["desired"],
                avoid_desecrate_mod=DESECRATE["modifier"]["avoid"],
            )
            log_desecrate_options(options=desecrate_options)
            select_desecrate_mod(
                desired_desecrate_mod_position=desecrate_options[
                    "desired_desecrate_mod"
                ]["position"],
                avoid_desecrate_mod_position=desecrate_options["avoid_desecrate_mod"][
                    "position"
                ],
            )
            click_well_of_souls_confirm_button()
            wait_for(
                locate_well_of_souls_logo,
                raise_error=WellOfSoulsLogoNotLocated,
            )

            if not desecrate_options["desired_desecrate_mod"]["found"]:
                move_item_from_well_of_souls()
                continue

            move_item_from_well_of_souls()
            return True

        currencies_activate_stack_sizes = check_currencies_activate_stack_sizes()
        if not currencies_activate_stack_sizes:
            update_process(
                activity="closing_well_of_souls",
                location="well_ouf_souls",
            )
            return None

        currencies_used = use_currencies_on_item(item_position=item_position)
        print("currencies_used", currencies_used)
        if not currencies_used:
            update_process(
                activity="closing_well_of_souls",
                location="well_ouf_souls",
            )
            return None

        to_well_of_souls(desecrated_item_position=item_position)
        remove_sold_item_notification_popup()
        wait_for(
            locate_well_of_souls_reveal_button,
            raise_error=WellOfSoulsRevealButtonNotLocated,
        )
        move_to(
            STARTING_POSITIONS["crafts"]["desecrate"]["well_of_souls_reveal_button"],
            duration=DESECRATE["mouse_movement_duration"],
        )
        pyautogui.click()
        sleep(0.05, random_delay=False)
        currencies_activate_used()

        random_desecrate_attempt_count_flag = 5
        random_desecrate_attempt_count_limit = random.randint(10, 20)
        if (
            not DESECRATE["session_desecrate_attempt_count"]
            % random_desecrate_attempt_count_flag
            == 0
            and DESECRATE["session_desecrate_attempt_count"]
            < random_desecrate_attempt_count_limit
        ):
            randomize_mouse_movement_before_reroll_button(
                desecrate_attempt_count=DESECRATE["session_desecrate_attempt_count"]
            )

        move_to(
            STARTING_POSITIONS["crafts"]["desecrate"]["well_of_souls_reroll_button"],
            duration=0.3,
        )

        remove_sold_item_notification_popup()
        wait_for(
            locate_desecrated_third_option,
            raise_error=DesecrateThirdOptionNotLocated,
        )

        DESECRATE["session_desecrate_attempt_count"] += 1
        DESECRATE["total_desecrate_attempt_count"] += 1

        remove_sold_item_notification_popup()
        desecrate_options = wait_for(
            locate_desecrate_options, raise_error=DesecrateOptionsNotLocated
        )
        log_desecrate_options(options=desecrate_options)
        desecrate_options = handle_desecrate_options(
            desecrate_options=desecrate_options,
            desired_desecrate_mod=DESECRATE["modifier"]["desired"],
            avoid_desecrate_mod=DESECRATE["modifier"]["avoid"],
        )

        if desecrate_options["desired_desecrate_mod"]["found"]:
            remove_sold_item_notification_popup()
            DESECRATE["session_items_desecrated"] += 1
            DESECRATE["total_items_desecrated"] += 1
            select_desecrate_mod(
                desired_desecrate_mod_position=desecrate_options[
                    "desired_desecrate_mod"
                ]["position"],
            )
            click_well_of_souls_confirm_button()
            wait_for(
                locate_well_of_souls_logo,
                raise_error=WellOfSoulsLogoNotLocated,
            )
            move_item_from_well_of_souls()
            return True

        remove_sold_item_notification_popup()
        reroll_desecrate_mods()

        random_desecrate_attempt_count_flag = 7
        random_desecrate_attempt_count_limit = random.randint(10, 20)
        if (
            not DESECRATE["session_desecrate_attempt_count"]
            % random_desecrate_attempt_count_flag
            == 0
            and DESECRATE["session_desecrate_attempt_count"]
            < random_desecrate_attempt_count_limit
        ):
            randomize_mouse_movement_after_reroll_buton(
                desecrate_attempt_count=DESECRATE["session_desecrate_attempt_count"]
            )

        remove_sold_item_notification_popup()
        wait_for(
            locate_desecrated_third_option,
            raise_error=DesecrateThirdOptionNotLocated,
        )
        desecrate_options = wait_for(
            locate_desecrate_options, raise_error=DesecrateOptionsNotLocated
        )
        log_desecrate_options(options=desecrate_options)

        desecrate_options = handle_desecrate_options(
            desecrate_options=desecrate_options,
            desired_desecrate_mod=DESECRATE["modifier"]["desired"],
            avoid_desecrate_mod=DESECRATE["modifier"]["avoid"],
        )

        if desecrate_options["desired_desecrate_mod"]["found"]:
            remove_sold_item_notification_popup()
            DESECRATE["session_items_desecrated"] += 1
            DESECRATE["total_items_desecrated"] += 1
            select_desecrate_mod(
                desired_desecrate_mod_position=desecrate_options[
                    "desired_desecrate_mod"
                ]["position"],
            )
            click_well_of_souls_confirm_button()
            wait_for(locate_well_of_souls_logo)
            move_item_from_well_of_souls()
            return True

        select_desecrate_mod(
            avoid_desecrate_mod_position=desecrate_options["avoid_desecrate_mod"][
                "position"
            ]
        )

        remove_sold_item_notification_popup()
        click_well_of_souls_confirm_button()
        wait_for(locate_well_of_souls_logo, raise_error=WellOfSoulsLogoNotLocated)
        move_item_from_well_of_souls()


def start_desecrating_items():
    while True:
        DESECRATE["random_desecrate_attempt_pause"] = random.randint(20, 30)

        well_of_souls_abyss_symbol_button = locate_well_of_souls_abyss_symbol_button()

        if well_of_souls_abyss_symbol_button:
            click_well_of_souls_abyss_symbol_button()
            wait_for(locate_well_of_souls_logo, raise_error=WellOfSoulsLogoNotLocated)

        if not well_of_souls_abyss_symbol_button:
            well_of_souls_logo = locate_well_of_souls_logo()
            if not well_of_souls_logo:
                wait_for(
                    locate_well_of_souls_abyss_symbol_button,
                    wait_attempt_threshold=10,
                    raise_error=WellOfSoulsAbyssSymbolButtonNotLocated,
                )
                click_well_of_souls_abyss_symbol_button()
                wait_for(
                    locate_well_of_souls_logo, raise_error=WellOfSoulsLogoNotLocated
                )

        well_of_souls_empty_item_slot = locate_well_of_souls_empty_item_slot()
        if not well_of_souls_empty_item_slot:
            move_to(
                STARTING_POSITIONS["crafts"]["desecrate"]["well_of_souls_item_slot"],
                duration=DESECRATE["mouse_movement_duration"],
            )
            with pyautogui.hold("ctrl"):
                sleep(0.04)
                pyautogui.click()
                sleep(0.1)

        well_of_souls_reveal_button = locate_well_of_souls_reveal_button()
        desecrated_item_position = get_inventory_item_slot_position(
            inventory_number=DESECRATE["session_items_desecrated"],
            item_size=DESECRATE["item_size"],
        )

        if well_of_souls_reveal_button:
            click_well_of_souls_reveal_button()

            desecrate_options = wait_for(
                locate_desecrate_options, raise_error=DesecrateOptionsNotLocated
            )
            log_desecrate_options(options=desecrate_options)

            desecrate_options = handle_desecrate_options(
                desecrate_options=desecrate_options,
                desired_desecrate_mod=DESECRATE["modifier"]["desired"],
                avoid_desecrate_mod=DESECRATE["modifier"]["avoid"],
            )

            DESECRATE["session_desecrate_attempt_count"] += 1
            DESECRATE["total_desecrate_attempt_count"] += 1
            select_desecrate_mod(
                desired_desecrate_mod_position=desecrate_options[
                    "desired_desecrate_mod"
                ]["position"],
                avoid_desecrate_mod_position=desecrate_options["avoid_desecrate_mod"][
                    "position"
                ],
            )
            if desecrate_options["desired_desecrate_mod"]["found"]:
                DESECRATE["session_items_desecrated"] += 1
                DESECRATE["total_items_desecrated"] += 1

            click_well_of_souls_confirm_button()
            wait_for(locate_well_of_souls_logo, raise_error=WellOfSoulsLogoNotLocated)
            move_item_from_well_of_souls()

        if (
            DESECRATE["session_items_desecrated"]
            >= DESECRATE["items_in_inventory_count"]
        ):
            print(f'desecrated {DESECRATE["session_items_desecrated"]} items...')
            break

        if DESECRATE["total_items_desecrated"] >= DESECRATE["max_items_to_desecrate"]:
            print(f"maximum items desecrated...")
            DESECRATE["is_craft_finished"] = True
            break

        desecrate_item_craft_cycle = handle_desecrate_item_craft_cycle(
            item_position=desecrated_item_position
        )
        if not desecrate_item_craft_cycle:
            break

    return True


def update_inventory_craft_currencies_positions(currencies):

    for currency in currencies:
        positions = get_inventory_currencies_positions(currency["name"])
        currency["inventory"]["positions"] = positions

    return True


def update_inventory_craft_currencies_stack_sizes(currencies):
    for currency in currencies:
        stack_size = 0
        for position in currency["inventory"]["positions"]:
            move_to(position)
            item_data = get_copied_item_data()
            currency_name = get_currency_name(item_data)
            print(currency_name)
            if currency_name != currency["name"]:
                continue

            currency_stack_left = get_currency_stack_size(item_data)
            stack_size += currency_stack_left

        currency["inventory"]["stack_size"] = stack_size

    return True


def handle_finished_craft():
    join_hideout()
    wait_for(locate_hideout_edit_arrow, raise_error=HideoutEditArrowsNotLocated)
    update_process(
        location="hideout",
        activity="finished_crafting_handling_finished_items_and_unused_currencies",
    )
    open_hideout_stash()
    wait_for(locate_stash_logo, raise_error=StashLogoNotLocated)
    finished_items_and_unused_currencies = handle_finished_items_and_unused_currencies()
    print("desecrating items is finished!")
    close_stash()

    return finished_items_and_unused_currencies


def desecrate():
    try:
        global MAIN_LOOP_COUNT, DESECRATE
        for i, DESECRATE in enumerate(DESECRATE_DATA):
            if i < MAIN_LOOP_COUNT:
                continue

            for _ in range(0, DESECRATE["maximum_sessions_attempts"]):
                if DESECRATE["is_craft_finished"]:
                    handle_finished_craft()
                    break

                elif (
                    DESECRATE["total_items_desecrated"]
                    >= DESECRATE["max_items_to_desecrate"]
                    or DESECRATE["total_desecrate_attempt_count"]
                    >= DESECRATE["max_desecrate_attempts"]
                ):
                    DESECRATE["is_craft_finished"] = True
                elif (
                    DESECRATE["process"]["location"] == "hideout"
                    and DESECRATE["process"]["activity"]
                    == "ready_to_teleport_to_well_of_souls"
                ):
                    from_hideout_to_well_of_souls()
                    update_process(
                        location="well_of_souls",
                        activity="ready_to_open_well_of_souls_stash_to_start_desecrating_items",
                    )
                elif (
                    DESECRATE["process"]["location"] == "well_of_souls"
                    and DESECRATE["process"]["activity"]
                    == "ready_to_open_well_of_souls_stash_to_start_desecrating_items"
                ):
                    move_to(STARTING_POSITIONS["stash"]["well_of_souls"]["position"])
                    sleep(0.5)
                    pyautogui.click()
                    sleep(0.5)
                    wait_for(locate_stash_logo, raise_error=StashLogoNotLocated)
                    update_process(
                        location="well_of_souls",
                        activity="ready_to_handle_blank_items_and_crafting_materials",
                    )

                elif (
                    DESECRATE["process"]["location"] == "well_of_souls"
                    and DESECRATE["process"]["activity"]
                    == "ready_to_handle_blank_items_and_crafting_materials"
                ):
                    blank_items_and_crafting_currencies = (
                        handle_blank_items_and_crafting_currencies()
                    )
                    if not blank_items_and_crafting_currencies:
                        update_process(
                            location="well_of_souls",
                            activity="ready_to_handle_finishd_items_and_unused_materials",
                        )
                        DESECRATE["is_craft_finished"] = True
                    else:
                        update_item_class()
                        update_desecrate_currency()
                        update_process(
                            location="well_of_souls",
                            activity="ready_to_activate_currencies",
                        )

                elif (
                    DESECRATE["process"]["location"] == "well_of_souls"
                    and DESECRATE["process"]["activity"]
                    == "ready_to_activate_currencies"
                ):
                    activate_currencies(currencies=DESECRATE["currencies"]["activate"])
                    update_process(
                        location="well_of_souls",
                        activity="ready_to_travel_to_well_of_souls_abyss_logo",
                    )

                elif (
                    DESECRATE["process"]["location"] == "well_of_souls"
                    and DESECRATE["process"]["activity"]
                    == "ready_to_travel_to_well_of_souls_abyss_logo"
                ):
                    move_from_stash_to_well_of_souls_abyss_symbol_button()
                    update_process(
                        location="well_of_souls",
                        activity="ready_to_start_desecrating_items",
                    )

                elif (
                    DESECRATE["process"]["location"] == "well_of_souls"
                    and DESECRATE["process"]["activity"]
                    == "ready_to_start_desecrating_items"
                ):

                    reset_session_desecrate_count()
                    done_desecrating = start_desecrating_items()
                    if not done_desecrating:
                        continue

                    update_process(
                        location="well_of_souls",
                        activity="closing_well_of_souls_and_inventory",
                    )

                elif (
                    DESECRATE["process"]["location"] == "well_of_souls"
                    and DESECRATE["process"]["activity"]
                    == "closing_well_of_souls_and_inventory"
                ):

                    close_well_of_souls()
                    close_inventory()
                    wait_for(
                        locate_well_of_souls_abyss_symbol_button,
                        raise_error=WellOfSoulsAbyssSymbolButtonNotLocated,
                    )

                    update_process(
                        location="well_of_souls",
                        activity="ready_to_travel_from_well_of_souls_abyss_symbol_button_to_stash",
                    )

                elif (
                    DESECRATE["process"]["location"] == "well_of_souls"
                    and DESECRATE["process"]["activity"]
                    == "ready_to_travel_from_well_of_souls_abyss_symbol_button_to_stash"
                ):
                    move_from_well_of_souls_abyss_logo_to_stash()
                    update_process(
                        location="well_of_souls",
                        activity="ready_to_handle_finishd_items_and_unused_materials",
                    )

                elif (
                    DESECRATE["process"]["location"] == "well_of_souls"
                    and DESECRATE["process"]["activity"]
                    == "ready_to_handle_finishd_items_and_unused_materials"
                ):
                    open_well_of_souls_stash()
                    finished_items_and_unused_currencies = (
                        handle_finished_items_and_unused_currencies()
                    )
                    if not finished_items_and_unused_currencies:
                        DESECRATE["is_craft_finished"] = True
                        continue

                    update_process(
                        location="well_of_souls",
                        activity="ready_to_handle_blank_items_and_crafting_materials",
                    )

                else:
                    raise RuntimeError(f"unknown process state {DESECRATE['process']}")
        MAIN_LOOP_COUNT += 1

    except PoeCharacterNotActive:
        print("poe character not active, exiting script!")
        exit()

    except WellOfSoulsLogoNotLocated:
        well_of_souls_abyss_symbol_button = locate_well_of_souls_abyss_symbol_button()
        if not well_of_souls_abyss_symbol_button:
            print("well of souls abyss symbol button not located, exiting script")
            exit()

        click_well_of_souls_abyss_symbol_button()
        sleep(3, random_delay=False)
        well_of_souls_logo = locate_well_of_souls_logo()

        if not well_of_souls_logo:
            print("well of souls logo not located, exiting script!")
            exit()

        return desecrate()

    except (DesecrateOptionsNotLocated, DesecrateThirdOptionNotLocated):
        well_of_souls_reveal_button = locate_well_of_souls_reveal_button()
        if not well_of_souls_reveal_button:
            print("well of souls reveal button not located, exiting script!")
            exit()

        return desecrate()

    except WellOfSoulsAbyssSymbolButtonNotLocated:

        well_of_souls_abyss_symbol_button = None
        for _ in range(0, 10):
            well_of_souls_abyss_symbol_button = (
                locate_well_of_souls_abyss_symbol_button()
            )

            if well_of_souls_abyss_symbol_button:
                break

            with pyautogui.hold(HOTKEYS["move_up"]):
                sleep(0.5, random_delay=False)

        if well_of_souls_abyss_symbol_button:
            click_well_of_souls_abyss_symbol_button()
            sleep(1)
            return desecrate()

        pyautogui.press("esc")
        sleep(1, random_delay=False)
        well_of_souls_abyss_symbol_button = locate_well_of_souls_abyss_symbol_button()

        if well_of_souls_abyss_symbol_button:
            click_well_of_souls_abyss_symbol_button()
            sleep(1)
            return desecrate()

        print("unable to locate well of souls abyss symbol button, exiting script!")
        exit()

    except WellOfSoulsRevealButtonNotLocated:

        with pyautogui.hold(HOTKEYS["move_up"]):
            sleep(2, random_delay=False)

        with pyautogui.hold("d"):
            sleep(1, random_delay=False)

        well_of_souls_abyss_symbol_button = locate_well_of_souls_abyss_symbol_button()

        if well_of_souls_abyss_symbol_button:
            return desecrate()

        print("unable to locate well of souls abyss symbol button, exiting script!")
        exit()

    except StashLogoNotLocated:

        if (
            DESECRATE["process"]["location"] == "hideout"
            and DESECRATE["process"]["activity"]
            == "finished_crafting_handling_finished_items_and_unused_currencies"
        ):
            open_hideout_stash()
            sleep(2, random_delay=False)

            stash_logo = locate_stash_logo()
            if not stash_logo:
                print("unable to locate stash logo, exiting script!")
                exit()

            return desecrate()

        elif (
            DESECRATE["process"]["location"] == "well_of_souls"
            and DESECRATE["process"]["activity"]
            == "ready_to_open_well_of_souls_stash_to_start_desecrating_items"
        ):
            move_to(STARTING_POSITIONS["stash"]["well_of_souls"]["position"])
            pyautogui.click()
            sleep(2)
            stash_logo = locate_stash_logo()
            if not stash_logo:
                print("unable to locate stash logo, exiting script!")
                exit()

        return desecrate()

    except HideoutEditArrowsNotLocated:
        join_hideout()
        sleep(10, random_delay=False)
        hideout_edit_arrow = locate_hideout_edit_arrow()
        if not hideout_edit_arrow:
            print("unable to teleport to hideout, exiting script")
            exit()

        return desecrate()

    except TeleportsLogoNotLocated:
        hideout_edit_arrow = locate_hideout_edit_arrow()

        if hideout_edit_arrow:
            click_on_waypoint()
            sleep(1, random_delay=False)
            return desecrate()

        print("unable to teleport, exiting script!")

        return None

    except WellOfSoulsMountainTopLeftNotLocated:
        teleports_logo = locate_teleports_logo()
        if teleports_logo:
            pyautogui.press("esc")
            sleep(1, random_delay=False)

        hideout_edit_arrow = locate_hideout_edit_arrow()
        if hideout_edit_arrow:
            return desecrate()

        print("unable locate well of souls mountain top left area, exiting script!")
        return None

    except InventoryLogoNotLocated:
        pyautogui.hotkey(HOTKEYS["inventory"])
        sleep(1, random_delay=False)

        inventory_logo = locate_inventory_logo()
        if not inventory_logo:
            print("unable to locate inventory logo, exiting script!")
            exit()

        return desecrate()


# def remove_desecrate_tooltip_popup():
#     tool
# tip = locate_image(
#         folder_path=FOLDER_PATHS["assets"]["images"]["crafts"]["desecrate"],
#         image_name=IMAGE_NAMES["crafts"]["desecrate"][
#             "desecrated_modifiers_tooltip_popup"
#         ],
#         region=REGIONS["crafts"]["desecrate"]["desecrated_modifiers_tooltip_popup"],
#         confidence=0.8,
#     )

#     pyautogui.moveTo(tooltip["position"])


# max_items_to_desecrate = 10
# max_desecrate_attempts = 155
# avoid_desecrate_mod = "increased global armour, evasion and energy"
# desired_desecrate_mod = "(4[0-9]|50).*spirit"
# desired_desecrate_mod = "(2[7-9]|30)%.*spell damage"
# desired_desecrate_mod = "3.*spell.*lls"
# desired_desecrate_mod = "3.*proj.*lls"
# desired_desecrate_mod = "3.*mele.*lls"
# desired_desecrate_mod = "3.*proj.*lls|3.*mele.*lls"
# desired_desecrate_mod = "3[5-9].*inc.*crit.*nus"
# desired_desecrate_mod = "2[5-8].*cast speed"
# desired_desecrate_mod = "18([0-9]).*max.*mana|[7-8]%.*max.*mana"
# desired_desecrate_mod = "18([0-9]).*x.*na|[7-8]%.*x.*na|(4[7-9]|50).*it|(2[7-9]|30)%.*ll.*ge"
# desired_desecrate_mod = "18([0-9]).*max.*mana|[7-8]%.*max.*mana|(4[3-9]|50).*spirit"
# desired_desecrate_mod = "18([0-9]).*x.*na|[1-8]%.*x.*na|(4[0-9]|50).*it|(2[0-9]|30)%.*ll.*ge"


# essence_name = "perfect_essence_of_the_infinite"
# essence_name = "perfect_essence_of_enhancement"
# essence_name = "runic_alloy"
# desecrate_currency_name = "preserved_collarbone"
# currencies_to_use = [essence_name, desecrate_currency_name]
# shut_down()

# fix
# check in case max_craft_currency_stack_size_in_inventory is high, what happens if we still have low amount of currency in stash
# double check item before it starts desecrating, in case the item already has the desired mod or avoid mod desecrated
