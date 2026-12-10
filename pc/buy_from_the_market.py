import pyautogui, pyperclip, random
from utility.config import (
    STARTING_POSITIONS,
    IMAGE_NAMES,
    FOLDER_PATHS,
    REGIONS,
    BUY_FROM_THE_MARKET_DATA,
    HOTKEYS,
)
from utility.stash_management import (
    open_hideout_stash,
    locate_stash_logo,
    open_stash_tab,
    close_stash,
    check_normal_tab_bottom_right_corner_empty,
    check_quad_tab_bottom_right_corner_empty,
)
from utility.inventory_management import (
    from_inventory,
    get_inventory_empty_slots,
    locate_inventory_logo,
)
from utility.wait_for import wait_for
from utility.mouse import move_to
from utility.delay import sleep
from utility.item_data import get_copied_item_data
from utility.locate_image import locate_image
from utility.main import locate_character_active
from utility.regex import paste_regex, data_matches_regex
from utility.hideout_management import locate_hideout_edit_arrow, join_hideout
from utility.errors import (
    PoeCharacterNotActive,
    MarketPanelTravelButtonNotLocated,
    MarketPanelLogoNotLocated,
    MarketPanelSearchButtonNotLocated,
    StashLogoNotLocated,
    MerchantLogoNotLocated,
    HideoutEditArrowsNotLocated,
    InventorySpaceCheckFailed,
)

pyautogui.PAUSE = 0.01
MAIN_LOOP_COUNT = 0  # making sure that error can return to the right loop index
BUY_FROM_THE_MARKET = {}


def locate_merchant_logo(move_mouse=False):
    merchant_logo = locate_image(
        region=REGIONS["npcs"]["ange"]["merchant"]["buying"]["logo"],
        folder_path=FOLDER_PATHS["assets"]["images"]["npcs"]["ange"]["merchant"][
            "buying"
        ],
        image_name=IMAGE_NAMES["npcs"]["ange"]["merchant"]["buying"]["logo"],
        move_mouse=move_mouse,
    )

    if not merchant_logo:
        print("unable to locate marchant logo...")

    return merchant_logo


def locate_market_panel_search_button():
    search_button = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["market_panel"]["main"],
        image_name=IMAGE_NAMES["market_panel"]["main"]["search_button"],
        region=REGIONS["market_panel"]["main"]["search_button"],
    )

    if not search_button:
        print("unable to locate market panel search button...")

    return search_button


def click_market_panel_search_button():

    move_to(
        STARTING_POSITIONS["market_panel"]["search_button"],
        duration=BUY_FROM_THE_MARKET["mouse_movement_duration"],
    )
    pyautogui.click()
    sleep(0.04)


def locate_market_panel_search_results_text():
    market_panel_search_results_text = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["market_panel"]["search_results"],
        image_name=IMAGE_NAMES["market_panel"]["search_results"]["search_results_text"],
        region=REGIONS["market_panel"]["search_results"]["search_results_text"],
    )

    if not market_panel_search_results_text:
        print("unable to locate market panel search results text")
        return None

    return market_panel_search_results_text


def locate_market_panel_travel_to_hideout_button_item_exists(
    travel_to_hideout_button_position,
):
    market_item_travel_button_width = 50
    market_item_travel_button_height = 50
    offset = -10
    market_item_travel_button_region = (
        travel_to_hideout_button_position[0] + offset,
        travel_to_hideout_button_position[1] + offset,
        market_item_travel_button_width,
        market_item_travel_button_height,
    )

    market_item_exists = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["market_panel"]["search_results"],
        image_name=IMAGE_NAMES["market_panel"]["search_results"]["market_item_exists"],
        region=market_item_travel_button_region,
        confidence=0.88,
        min_color_match=0.88,
    )

    if not market_item_exists:
        print("market item does not exist...")

    return market_item_exists


def locate_market_panel_travel_to_hideout_button():
    travel_to_hideout_button = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["market_panel"]["search_results"],
        image_name=IMAGE_NAMES["market_panel"]["search_results"][
            "travel_to_hideout_button"
        ],
        region=REGIONS["market_panel"]["search_results"]["travel_to_hideout_button"],
        confidence=0.85,
        min_color_match=0.85,
        color_tolerance=20,
    )

    if not travel_to_hideout_button:
        print("unable to locate travel to hideout button...")

    return travel_to_hideout_button


def click_market_panel_travel_to_hideout_button(button_position):

    move_to(button_position, duration=BUY_FROM_THE_MARKET["mouse_movement_duration"])
    pyautogui.click()
    sleep(0.2)

    return True


def close_market_panel():
    pyautogui.press("esc")
    sleep(0.1)


def locate_market_panel_logo():

    market_panel_logo = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["market_panel"]["main"],
        image_name=IMAGE_NAMES["market_panel"]["main"]["logo"],
        region=REGIONS["market_panel"]["main"]["logo"],
    )

    if not market_panel_logo:
        print("unable to locate market panel logo...")

    return market_panel_logo


def open_market_panel():

    pyautogui.hotkey(HOTKEYS["market_panel"])
    sleep(0.05)

    return True


def paste_regex(regex):
    pyperclip.copy(regex)
    with pyautogui.hold("ctrl"):
        sleep(0.02)
        pyautogui.press("f")
        sleep(0.02)

    with pyautogui.hold("ctrl"):
        sleep(0.02)
        pyautogui.press("v")

    pyautogui.press("enter")
    sleep(0.02)

    return True


def locate_highlighted_item(first_found=True):

    located_highlighted_item = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["npcs"]["ange"]["merchant"][
            "buying"
        ],
        image_name=IMAGE_NAMES["npcs"]["ange"]["merchant"]["buying"][
            "item_highlight_1"
        ],
        region=REGIONS["npcs"]["ange"]["merchant"]["buying"]["item_area"],
        confidence=0.85,
        min_color_match=0.85,
        first_found=first_found,
    )
    if located_highlighted_item:
        return located_highlighted_item

    located_highlighted_item = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["npcs"]["ange"]["merchant"][
            "buying"
        ],
        image_name=IMAGE_NAMES["npcs"]["ange"]["merchant"]["buying"][
            "item_highlight_2"
        ],
        region=REGIONS["npcs"]["ange"]["merchant"]["buying"]["item_area"],
        confidence=0.85,
        min_color_match=0.85,
        first_found=first_found,
    )
    if located_highlighted_item:
        return located_highlighted_item

    print("unable to locate highlighted item...")
    return None


def buy_highlighted_item():
    print("buying highlighted item...")
    with pyautogui.hold("ctrl"):
        sleep(0.04)
        pyautogui.click()
        sleep(0.04)

    return True


def handle_price_different_warning():
    price_different_warning = locate_image(
        region=REGIONS["npcs"]["ange"]["merchant"]["buying"]["price_different_warning"],
        folder_path=FOLDER_PATHS["assets"]["images"]["npcs"]["ange"]["merchant"][
            "buying"
        ],
        image_name=IMAGE_NAMES["npcs"]["ange"]["merchant"]["buying"][
            "price_different_warning"
        ],
    )

    if price_different_warning:
        move_to(
            STARTING_POSITIONS["npcs"]["ange"]["merchant"]["buying"][
                "price_different_warning_ok_button"
            ],
            duration=BUY_FROM_THE_MARKET["mouse_movement_duration"],
        )
        pyautogui.click()
        sleep(0.15)

    return price_different_warning


def locate_leave_hideout_button():
    leave_hideout_button = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["market_panel"]["main"],
        image_name=IMAGE_NAMES["market_panel"]["main"]["leave_hideout_button"],
        region=REGIONS["market_panel"]["main"]["leave_hideout_button"],
    )

    if not leave_hideout_button:
        print("unable to locate leave hideout button...")

    return leave_hideout_button


def locate_merchant_regex():
    text_search_area = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["npcs"]["ange"]["merchant"][
            "buying"
        ],
        region=REGIONS["npcs"]["ange"]["merchant"]["buying"]["regex"],
        image_name=IMAGE_NAMES["npcs"]["ange"]["merchant"]["buying"]["regex"],
    )

    if not text_search_area:
        print("unable to locate merchant text search area..")

    return text_search_area


def handle_random_mouse_movement_based_on_items_bought(items_bought, fast=False):
    delay = 0.2

    if fast:
        delay = 0.1

    if items_bought % 2 == 0:
        move_to(
            STARTING_POSITIONS["npcs"]["ange"]["merchant"]["buying"][
                "top_side_of_merchant_items_area"
            ],
            duration=delay,
        )

    elif items_bought % 3 == 0:
        move_to(
            STARTING_POSITIONS["npcs"]["ange"]["merchant"]["buying"][
                "left_side_of_merchant_items_area"
            ],
            duration=delay,
        )
    else:
        move_to(
            STARTING_POSITIONS["npcs"]["ange"]["merchant"]["buying"][
                "right_side_of_merchant_items_area"
            ],
            duration=delay,
        )


def close_merchant():
    pyautogui.press("esc")
    pyautogui.sleep(0.2)


def move_mouse_close_to_market_panel_travel_button(button_position):
    offset_x = (-200, 0)
    offset_y = (-200, 200)
    move_to(
        position=button_position, offset_x=offset_x, offset_y=offset_y, duration=0.1
    )

    return True


def travel_to_hideout_from_market(travel_button_position):
    move_mouse_close_to_market_panel_travel_button(
        button_position=travel_button_position
    )
    click_market_panel_travel_to_hideout_button(button_position=travel_button_position)

    return True


def from_inventory_to_stash(full_inventory=False):
    open_hideout_stash()
    wait_for(locate_stash_logo, raise_error=StashLogoNotLocated)
    
    are_items_moved = False
    moving_items_attempted = False
    for tab in BUY_FROM_THE_MARKET["stash"]["tabs"]["purchased_items"]:
        if tab["is_full"]:
            continue

        empty_inventory_slots = get_inventory_empty_slots(full_inventory=full_inventory)
        if empty_inventory_slots:
            print("empty inventory")
            return True

        open_stash_tab(tab_index=tab["index"])

        from_inventory(
            item_size=BUY_FROM_THE_MARKET["item_size"],
            max_items_to_move=BUY_FROM_THE_MARKET["session_items_bought_count"],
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
        print("no space in finished items tabs!")
        return None

    return True


def get_max_inventory_items(item_size, inventory_size=(12, 5)):
    item_width, item_height = item_size
    inventory_width, inventory_height = inventory_size

    items_per_row = inventory_width // item_width
    rows_available = inventory_height // item_height

    return items_per_row * rows_available


def has_inventory_space(items_purchased_count, item_size, inventory_size=(12, 5)):
    max_items = get_max_inventory_items(item_size, inventory_size)
    return items_purchased_count < max_items


def handle_inventory_space_check(full_inventory=False):
    if full_inventory:
        inventory_logo = locate_inventory_logo(move_mouse=False)
        if not inventory_logo:
            print("inventory not open")
            pyautogui.hotkey(HOTKEYS["inventory"])
        sleep(0.5)

        empty_inventory_slots = get_inventory_empty_slots(
            move_mouse=True, full_inventory=full_inventory
        )

        return empty_inventory_slots

    # items_purchased_count = BUY_FROM_THE_MARKET["session_items_bought_count"]
    # item_size = BUY_FROM_THE_MARKET["item_size"]

    # inventory_space = has_inventory_space(
    #     items_purchased_count=items_purchased_count, item_size=item_size
    # )
    inventory_empty_slots = get_inventory_empty_slots(
        row_range=(1, 5), col_range=(10, 12), move_mouse=False
    )

    for inventory_empty_slot in inventory_empty_slots:
        if not inventory_empty_slot["is_empty"]:
            return None

    return True


def handle_purchased_items(full_inventory=False):
    join_hideout()
    wait_for(locate_hideout_edit_arrow, raise_error=HideoutEditArrowsNotLocated)
    from_inventory_to_stash(full_inventory=full_inventory)
    inventory_space_empty = handle_inventory_space_check(full_inventory=True)
    if not inventory_space_empty:
        return None

    return True


def start_buying():
    regex = BUY_FROM_THE_MARKET["regex"]
    pyperclip.copy(regex)

    for _ in range(0, BUY_FROM_THE_MARKET["max_teleport_attempts"]):

        market_panel_logo = locate_market_panel_logo()
        if not market_panel_logo:
            open_market_panel()
            wait_for(
                locate_market_panel_logo,
                delay=0.1,
                wait_attempt_threshold=50,
                raise_error=MarketPanelLogoNotLocated,
            )

        market_panel_travel_button = locate_market_panel_travel_to_hideout_button()
        if not market_panel_travel_button:
            wait_for(
                locate_market_panel_search_button,
                raise_error=MarketPanelSearchButtonNotLocated,
            )
            click_market_panel_search_button()
            if not BUY_FROM_THE_MARKET["market_running"]:
                sleep(0.5)
                click_market_panel_search_button()

            sleep(1, random_delay=False)  # enough time to search
            market_panel_travel_button = wait_for(
                locate_market_panel_travel_to_hideout_button,
                raise_error=MarketPanelTravelButtonNotLocated,
            )

        BUY_FROM_THE_MARKET["market_running"] = True

        travel_to_hideout_from_market(
            travel_button_position=market_panel_travel_button["position"]
        )

        market_panel_position_offset = -100
        move_to(
            (
                market_panel_travel_button["position"][0]
                + market_panel_position_offset,
                market_panel_travel_button["position"][1]
                + market_panel_position_offset,
                market_panel_travel_button["position"][0],
                market_panel_travel_button["position"][1],
            )
        )  # more random movement after travel to hideout button press

        sleep(2.5, random_delay=False)  # enough time to start traveling to hideout

        market_panel_search_results_text = locate_market_panel_search_results_text()
        market_item_exists = locate_market_panel_travel_to_hideout_button_item_exists(
            travel_to_hideout_button_position=market_panel_travel_button["position"]
        )
        market_panel_logo = locate_market_panel_logo()

        if (
            not market_item_exists
            and market_panel_logo
            and market_panel_search_results_text
        ):
            continue

        handle_random_mouse_movement_based_on_items_bought(
            items_bought=BUY_FROM_THE_MARKET["session_items_bought_count"]
        )

        market_panel_logo = locate_market_panel_logo()
        if market_panel_logo:
            close_market_panel()

        sleep(
            1, random_delay=False
        )  # its confirmed that we are traveling to someone's hideout

        wait_for(
            locate_character_active,
            raise_error=PoeCharacterNotActive,
            wait_attempt_threshold=1000,
        )
        handle_random_mouse_movement_based_on_items_bought(
            items_bought=BUY_FROM_THE_MARKET["session_items_bought_count"], fast=True
        )

        wait_for(
            locate_merchant_logo,
            delay=0.01,
            wait_attempt_threshold=50,
            raise_error=MerchantLogoNotLocated,
        )

        paste_regex(regex)
        sleep(1.5, random_delay=False)
        # merchant_text_search_area = locate_merchant_regex()
        # if merchant_text_search_area or not BUY_FROM_THE_MARKET["regex_used"]:
        #     paste_regex(regex)
        #     BUY_FROM_THE_MARKET["regex_used"] = True
        #     sleep(1)

        handle_random_mouse_movement_based_on_items_bought(
            items_bought=BUY_FROM_THE_MARKET["session_items_bought_count"], fast=True
        )

        first_highlight_found = False
        second_search_attempt = False
        last_highlighted_item_bought_position = (0, 0, 0, 0)
        last_highlighted_item_bought_position_offset = 5
        duplicate_purchase_attempts_count = 0
        max_duplicate_purchase_attempts = 100
        highlighted_item_position_offset_x = (10, 40)
        highlighted_item_position_offset_y = (5, 10)
        while True:

            wait_for(
                handle_inventory_space_check,
                raise_error=InventorySpaceCheckFailed,
                wait_attempt_threshold=3,
            )
            located_highlighted_item = locate_highlighted_item(
                first_found=first_highlight_found
            )

            if not located_highlighted_item:
                break

            if all(
                abs(current - previous) <= last_highlighted_item_bought_position_offset
                for current, previous in zip(
                    located_highlighted_item["position"],
                    last_highlighted_item_bought_position,
                )
            ):  # sometimes it tries to buy item on the same or similar position, we skip those
                duplicate_purchase_attempts_count += 1

                if duplicate_purchase_attempts_count >= max_duplicate_purchase_attempts:
                    break

                continue

            move_to(
                position=located_highlighted_item["position"],
                offset_x=highlighted_item_position_offset_x,
                offset_y=highlighted_item_position_offset_y,
                duration=BUY_FROM_THE_MARKET["mouse_movement_duration"],
            )  # highlight of the item is on the top left side, we move the mouse slightly to the right bottom

            item_data = get_copied_item_data()
            regex_match = data_matches_regex(regex=regex, data=item_data)

            if not regex_match:
                move_to(
                    STARTING_POSITIONS["npcs"]["ange"]["merchant"]["buying"][
                        "bottom_side_of_merchant_items_area"
                    ]
                )  # so it doesn't cover next highlight search
                first_highlight_found = True
                if second_search_attempt:
                    break

                second_search_attempt = True
                continue

            random_flag = random.randint(2, 3)  # more randomness
            if BUY_FROM_THE_MARKET["session_items_bought_count"] % random_flag == 0:
                move_to(
                    position=located_highlighted_item["position"],
                    offset_x=highlighted_item_position_offset_x,
                    offset_y=highlighted_item_position_offset_y,
                    duration=BUY_FROM_THE_MARKET["mouse_movement_duration"],
                )

            buy_highlighted_item()
            last_highlighted_item_bought_position = located_highlighted_item["position"]
            duplicate_purchase_attempts_count = 0

            is_warning_showing = handle_price_different_warning()
            if is_warning_showing:
                move_to(
                    STARTING_POSITIONS["screen"]["top"]
                )  # so the item text doesn't cover other items, as the mouse after OK button will land in merchant tab area
            else:
                move_to(
                    position=located_highlighted_item["position"],
                    offset_x=highlighted_item_position_offset_x,
                    offset_y=highlighted_item_position_offset_y,
                    duration=BUY_FROM_THE_MARKET["mouse_movement_duration"],
                )  # more randomness after buying an item

            BUY_FROM_THE_MARKET["session_items_bought_count"] += 1
            BUY_FROM_THE_MARKET["total_items_bought_count"] += 1

            if (
                BUY_FROM_THE_MARKET["total_items_bought_count"]
                >= BUY_FROM_THE_MARKET["max_items_to_buy"]
            ):
                return True


def update_process(location, activity):
    BUY_FROM_THE_MARKET["process"]["location"] = location
    BUY_FROM_THE_MARKET["process"]["activity"] = activity


def reset_session_count():
    BUY_FROM_THE_MARKET["session_items_bought_count"] = 0


def buy_from_the_market():

    try:
        global BUY_FROM_THE_MARKET, MAIN_LOOP_COUNT
        for i, BUY_FROM_THE_MARKET in enumerate(BUY_FROM_THE_MARKET_DATA):
            if i < MAIN_LOOP_COUNT:
                continue

            for _ in range(BUY_FROM_THE_MARKET["max_market_attempts"]):
                if (
                    BUY_FROM_THE_MARKET["process"]["location"] == "hideout"
                    and BUY_FROM_THE_MARKET["process"]["activity"]
                    == "ready_to_start_buying_items"
                ):
                    start_buying()
                    update_process(
                        location="hideout", activity="ready_to_handle_purchased_items"
                    )

                elif (
                    BUY_FROM_THE_MARKET["process"]["location"] == "hideout"
                    and BUY_FROM_THE_MARKET["process"]["activity"]
                    == "ready_to_handle_purchased_items"
                ):
                    sleep(0.5)  # so it doesn't instantly travel back to hideout
                    purchased_items_handled = handle_purchased_items()

                    if not purchased_items_handled:
                        handle_purchased_items(full_inventory=True)

                    close_stash()
                    BUY_FROM_THE_MARKET["session_items_bought_count"] = 0

                    if (
                        BUY_FROM_THE_MARKET["total_items_bought_count"]
                        >= BUY_FROM_THE_MARKET["max_items_to_buy"]
                    ):
                        break

                    reset_session_count()
                    update_process(
                        location="hideout", activity="ready_to_start_buying_items"
                    )
        MAIN_LOOP_COUNT += 1
        return True
    except MarketPanelLogoNotLocated:
        open_market_panel()
        sleep(3, random_delay=False)
        market_panel_logo = locate_market_panel_logo()
        if not market_panel_logo:
            print("market panel not opening, exiting script!")
            exit()

        return buy_from_the_market()

    except MerchantLogoNotLocated:
        leave_hideout_button = locate_leave_hideout_button()

        if leave_hideout_button:
            return buy_from_the_market()

        merchant_logo = locate_merchant_logo()

        if merchant_logo:
            return buy_from_the_market()

        print("unable to locate hideout button or merchant logo, exiting script!")
        exit()

    except MarketPanelSearchButtonNotLocated:
        market_panel_logo = locate_market_panel_logo()
        if market_panel_logo:
            print(
                "able to locate market panel logo but not market panel search button, exiting script!"
            )
            exit()

        open_market_panel()
        sleep(5, random_delay=False)
        market_panel_search_button = locate_market_panel_search_button()

        if not market_panel_search_button:
            print(
                "unable to locate market panel search button or market panel logo, exiting script!"
            )
            exit()

        return buy_from_the_market()

    except MarketPanelTravelButtonNotLocated:
        market_panel_logo = locate_market_panel_logo()
        if not market_panel_logo:
            open_market_panel()
            sleep(3, random_delay=False)

            market_panel_logo = locate_market_panel_logo()
            sleep(3, random_delay=False)

            if not market_panel_logo:
                print("market panel not opening, exiting script!")
                exit()

        market_panel_search_button = locate_market_panel_search_button()
        if not market_panel_search_button:
            print("market panel search button not located, exiting script!")
            exit()

        click_market_panel_search_button()
        sleep(3, random_delay=False)

        market_panel_travel_to_hideout_button = (
            locate_market_panel_travel_to_hideout_button()
        )
        if not market_panel_travel_to_hideout_button:
            print(
                "market panel travel button no more located, no more items to buy, exiting script!"
            )
            exit()

        return buy_from_the_market()

    except HideoutEditArrowsNotLocated:

        join_hideout()
        sleep(10, random_delay=False)
        hideout_edit_arrow = locate_hideout_edit_arrow()

        if not hideout_edit_arrow:
            print("character not active, exiting script!")
            exit()

        return buy_from_the_market()

    except InventorySpaceCheckFailed:
        character_active = locate_character_active()

        if not character_active:
            print(
                "inventory space check failed as character is not active, exiting script!"
            )
            exit()

        update_process(location="hideout", activity="ready_to_handle_purchased_items")
        return buy_from_the_market()


# "regex": '"heavy belt" "rarity: normal" "i.*vel:" "~b/o ([0-9]|(1|2)[0-9]) exa"',  # e
empty_inventory_slots = get_inventory_empty_slots(full_inventory=True)
print(empty_inventory_slots)
