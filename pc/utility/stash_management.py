import pyautogui, random
from utility.mouse import move_to
from utility.delay import sleep
from utility.regex import paste_regex
from utility.config import (
    FOLDER_PATHS,
    IMAGE_NAMES,
    REGIONS,
    PIXEL_SIZES,
    STARTING_POSITIONS,
)
from utility.locate_image import locate_image
from utility.move_item import move_item


def close_stash():
    exit_button_image_res = locate_image(
        region=REGIONS["stash"]["main"]["exit_button"],
        folder_path=FOLDER_PATHS["assets"]["images"]["stash"]["main"],
        image_name=IMAGE_NAMES["stash"]["main"]["exit_button"],
    )

    if not exit_button_image_res:
        print("stash exit button not found...")
        return None

    move_to(exit_button_image_res["position"])
    sleep(0.05)
    pyautogui.click()
    sleep(0.5)

    stash_logo_image_res = locate_image(
        region=REGIONS["stash"]["main"]["logo"],
        folder_path=FOLDER_PATHS["assets"]["images"]["stash"]["main"],
        image_name=IMAGE_NAMES["stash"]["main"]["logo"],
    )

    if not stash_logo_image_res:
        return None

    print(f"Stash closed...")
    return stash_logo_image_res


def open_hideout_stash():

    print(f"Opening stash...")
    move_to(STARTING_POSITIONS["stash"]["main"]["position"])
    sleep(0.1)
    pyautogui.click()
    sleep(0.1)

    return True


def open_well_of_souls_stash(position):
    move_to(position=position)
    pyautogui.click()
    sleep(0.05)

    return True


def locate_stash_logo(move_mouse=True):
    logo_position = (
        REGIONS["stash"]["main"]["logo"][0],
        REGIONS["stash"]["main"]["logo"][1],
        REGIONS["stash"]["main"]["logo"][0] + REGIONS["stash"]["main"]["logo"][2],
        REGIONS["stash"]["main"]["logo"][1] + REGIONS["stash"]["main"]["logo"][3],
    )
    if move_mouse:
        move_to(logo_position, duration=0.1)
        
    stash_logo_res = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["stash"]["main"],
        image_name=IMAGE_NAMES["stash"]["main"]["logo"],
        region=REGIONS["stash"]["main"]["logo"],
    )

    if not stash_logo_res:
        print("unable to locate stash logo...")

    return stash_logo_res


def locate_normal_tab_empty_slots(
    col_range=(0, 12), row_range=(0, 12), full_stash=False
):
    first_slot = STARTING_POSITIONS["stash"]["tabs"]["normal"]["first_slot"]
    slot_w, slot_h = PIXEL_SIZES["stash"]["tabs"]["normal"]["slot"]

    empty_slots = []

    move_to(
        STARTING_POSITIONS["stash"]["main"]["bottom_side"],
        duration=0.1,
    )

    if full_stash:
        empty_slots = locate_image(
            folder_path=FOLDER_PATHS["assets"]["images"]["stash"]["tabs"]["normal"],
            image_name=IMAGE_NAMES["stash"]["tabs"]["normal"]["empty_slots"],
            region=REGIONS["stash"]["tabs"]["normal"]["area"],
            confidence=0.99,
        )

        if not empty_slots:
            print("stash is not fully empty...")

        return empty_slots

    for i in range(col_range[0], col_range[1]):
        for j in range(row_range[0], row_range[1]):
            left = first_slot[0] + slot_w * i
            top = first_slot[1] + slot_h * j

            slot_region = (left, top, slot_w, slot_h)  # (left, top, width, height)
            is_empty = locate_image(
                folder_path=FOLDER_PATHS["assets"]["images"]["stash"]["tabs"]["normal"],
                image_name=IMAGE_NAMES["stash"]["tabs"]["normal"]["empty_slot"],
                region=slot_region,
            )
            empty_slots.append({"slot": (i, j), "is_empty": bool(is_empty)})

    return empty_slots


def locate_quad_tab_empty_slots(col_range=(0, 5), row_range=(0, 24), full_stash=False):
    first_slot = STARTING_POSITIONS["stash"]["tabs"]["quad"]["first_slot"]
    slot_w, slot_h = PIXEL_SIZES["stash"]["tabs"]["quad"]["slot"]

    empty_slots = []

    move_to(
        STARTING_POSITIONS["stash"]["main"]["bottom_side"],
        duration=0.1,
    )

    if full_stash:
        empty_slots = locate_image(
            folder_path=FOLDER_PATHS["assets"]["images"]["stash"]["tabs"]["quad"],
            image_name=IMAGE_NAMES["stash"]["tabs"]["quad"]["empty_slots"],
            region=REGIONS["stash"]["tabs"]["quad"]["area"],
            confidence=0.99,
        )

        if not empty_slots:
            print("stash is not fully empty...")

        return empty_slots

    for i in range(col_range[0], col_range[1]):
        for j in range(row_range[0], row_range[1]):
            left = first_slot[0] + slot_w * i
            top = first_slot[1] + slot_h * j

            slot_region = (left, top, slot_w, slot_h)  # (left, top, width, height)
            is_empty = locate_image(
                folder_path=FOLDER_PATHS["assets"]["images"]["stash"]["tabs"]["quad"],
                image_name=IMAGE_NAMES["stash"]["tabs"]["quad"]["empty_slot"],
                region=slot_region,
            )
            empty_slots.append({"slot": (i, j), "is_empty": bool(is_empty)})

    return empty_slots


def locate_currency_in_currency_tab(currency_name):

    modified_currency_name = currency_name.replace("_", " ")
    modified_currency_name = '"^' + modified_currency_name + '$"'
    offset_x = random.randint(10, 40)
    paste_regex(regex=modified_currency_name)
    sleep(0.1)
    move_to(STARTING_POSITIONS["stash"]["main"]["bottom_side"], duration=0.1)
    currency_in_currency_tab = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["stash"]["tabs"]["currency"],
        image_name=IMAGE_NAMES["stash"]["tabs"]["currency"]["highlight"],
        region=REGIONS["stash"]["tabs"]["currency"]["area"],
        confidence=0.9,
    )

    if not currency_in_currency_tab:
        print("unable to locate currency in currency tab")

        return None

    currency_in_currency_tab["position"] = (
        currency_in_currency_tab["position"][0] + offset_x,
        currency_in_currency_tab["position"][1],
        currency_in_currency_tab["position"][2] + offset_x,
        currency_in_currency_tab["position"][3],
    )

    return currency_in_currency_tab


def select_currency_in_currency_tab(currency_name):

    currency_in_currency_tab = locate_currency_in_currency_tab(currency_name)
    if not currency_in_currency_tab:
        print("unable to select currency in currency tab")

    move_to(position=currency_in_currency_tab["position"])
    pyautogui.rightClick()
    sleep(0.02)

    return currency_in_currency_tab


def open_stash_tab(tab_index, slow_load=True):
    # 0 is first tab
    offset_y = PIXEL_SIZES["stash"]["tab"][1] * tab_index
    move_to(
        (
            STARTING_POSITIONS["stash"]["tabs"]["first_tab"][0],
            STARTING_POSITIONS["stash"]["tabs"]["first_tab"][1] + offset_y,
            STARTING_POSITIONS["stash"]["tabs"]["first_tab"][2],
            STARTING_POSITIONS["stash"]["tabs"]["first_tab"][3] + offset_y,
        ),
        duration=0.2,
    )
    sleep(0.05)
    pyautogui.click()
    if slow_load:
        sleep(1)
    else:
        sleep(0.05)

    return True


def _build_normal_tab_cells(row_range, col_range, item_width, item_height, step):
    """All clickable slot anchors in the original column-by-column order."""
    col_stride = max(1, step * item_width)
    row_stride = max(1, step * item_height)
    return [
        (i, j)
        for i in range(col_range[0], col_range[1], col_stride)
        for j in range(row_range[0], row_range[1], row_stride)
    ]


def _randomize_normal_tab_order(cells, band_range=(1, 6)):
    """Visit every cell exactly once with only short moves.

    The grid is cut into bands of random thickness. Each band is zigzagged
    through, and the next band continues from where the last one ended.
    Randomness: band thickness, start corner, sweep direction, and whether
    bands are horizontal or vertical.
    """
    band_min = max(1, int(band_range[0]))
    band_max = max(band_min, int(band_range[1]))

    # randomly swap axes so bands are sometimes rows, sometimes columns
    transposed = random.random() < 0.5
    pts = {(c[1], c[0]) if transposed else (c[0], c[1]) for c in cells}

    A = sorted({p[0] for p in pts})  # axis the bands are stacked along
    B = sorted({p[1] for p in pts})  # axis we sweep along inside a band

    if random.random() < 0.5:
        A.reverse()  # start from the other side
    if random.random() < 0.5:
        B.reverse()  # sweep the other way first

    # cut A into bands of random thickness
    bands, i = [], 0
    while i < len(A):
        h = random.randint(band_min, band_max)
        bands.append(A[i : i + h])
        i += h

    order = []
    last = None
    sweep = B

    for band in bands:
        # enter the band at the edge closest to where we ended
        rows = band
        if last is not None and abs(band[-1] - last[0]) < abs(band[0] - last[0]):
            rows = band[::-1]

        for k, b in enumerate(sweep):
            column = rows if k % 2 == 0 else rows[::-1]
            for a in column:
                if (a, b) in pts:
                    order.append((a, b))

        if order:
            last = order[-1]
        sweep = sweep[::-1]  # next band sweeps back the other way

    if transposed:
        order = [(b, a) for a, b in order]
    return order


def from_normal_tab(
    row_range=(0, 12),
    col_range=(0, 12),  # normal stash tab is a 12x12 grid
    item_size=(1, 1),
    step=1,
    starting_slot=0,  # 0 is first slot
    max_items_to_move=None,  # None -> as many slots as fit the grid for this item size
    band_range=(1, 3),
):
    print("Moving from stash (normal tab)...")
    first_slot = STARTING_POSITIONS["stash"]["tabs"]["normal"]["first_slot"]
    slot_w, slot_h = PIXEL_SIZES["stash"]["tabs"]["normal"]["slot"]
    item_width, item_height = item_size

    # Only allow anchors where the whole item still fits inside the grid
    # (e.g. a 2-wide item can't be anchored in the last column)
    fit_col_range = (col_range[0], col_range[1] - item_width + 1)
    fit_row_range = (row_range[0], row_range[1] - item_height + 1)

    # Canonical (column by column) order of all valid anchors
    cells = _build_normal_tab_cells(
        fit_row_range, fit_col_range, item_width, item_height, step
    )

    # max_slots_to_cover is a COUNT of anchors; None means "all remaining"
    available = max(0, len(cells) - starting_slot)
    if max_items_to_move is None:
        max_items_to_move = available
    max_items_to_move = min(max_items_to_move, available)

    window = cells[starting_slot : starting_slot + max_items_to_move]
    if not window:
        print("No slots to cover.")
        return 0

    order = _randomize_normal_tab_order(window, band_range)

    slot_counter = starting_slot
    random_flag = random.randint(3, 5)
    previous = None

    move_to(
        position=STARTING_POSITIONS["stash"]["tabs"]["normal"]["middle_area"],
        duration=0.1,
    )
    move_to(
        position=STARTING_POSITIONS["stash"]["tabs"]["normal"]["middle_area"],
        duration=0.1,
    )

    pyautogui.keyDown("ctrl")
    try:
        sleep(0.05)

        for i, j in order:
            slot_counter += 1

            # small human-like pause when jumping to a different row/column
            if previous is not None and previous[0] != i and previous[1] != j:
                sleep(random.uniform(0.03, 0.12))
            previous = (i, j)

            move_to(
                (
                    first_slot[0] + slot_w * i,
                    first_slot[1] + slot_h * j,
                    first_slot[2] + slot_w * i,
                    first_slot[3] + slot_h * j,
                ),
                fast=True,
                duration=0.01,
            )

            # occasional extra click, same as in from_inventory
            if slot_counter % random_flag == 0:
                pyautogui.click()

            pyautogui.click()
    finally:
        pyautogui.keyUp("ctrl")

    return len(window)


def from_quad_tab(
    row_range=(0, 24),
    col_range=(0, 24),  # quad stash tab is a 24x24 grid
    item_size=(1, 1),
    step=1,
    starting_slot=0,  # 0 is first slot
    max_items_to_move=None,  # None -> as many slots as fit the grid for this item size
    band_range=(1, 3),
):
    print("Moving from stash (quad tab)...")
    first_slot = STARTING_POSITIONS["stash"]["tabs"]["quad"]["first_slot"]
    slot_w, slot_h = PIXEL_SIZES["stash"]["tabs"]["quad"]["slot"]
    item_width, item_height = item_size

    # Only allow anchors where the whole item still fits inside the grid
    # (e.g. a 2-wide item can't be anchored in the last column)
    fit_col_range = (col_range[0], col_range[1] - item_width + 1)
    fit_row_range = (row_range[0], row_range[1] - item_height + 1)

    # Canonical (column by column) order of all valid anchors
    cells = _build_normal_tab_cells(
        fit_row_range, fit_col_range, item_width, item_height, step
    )

    # max_items_to_move is a COUNT of anchors; None means "all remaining"
    available = max(0, len(cells) - starting_slot)
    if max_items_to_move is None:
        max_items_to_move = available
    max_items_to_move = min(max_items_to_move, available)

    window = cells[starting_slot : starting_slot + max_items_to_move]
    if not window:
        print("No slots to cover.")
        return 0

    order = _randomize_normal_tab_order(window, band_range)

    slot_counter = starting_slot
    random_flag = random.randint(3, 5)
    previous = None

    move_to(
        position=STARTING_POSITIONS["stash"]["tabs"]["quad"]["middle_area"],
        duration=0.1,
    )
    move_to(
        position=STARTING_POSITIONS["stash"]["tabs"]["quad"]["middle_area"],
        duration=0.1,
    )

    pyautogui.keyDown("ctrl")
    try:
        sleep(0.05)

        for i, j in order:
            slot_counter += 1

            # small human-like pause when jumping to a different row/column
            if previous is not None and previous[0] != i and previous[1] != j:
                sleep(random.uniform(0.03, 0.12))
            previous = (i, j)

            move_to(
                (
                    first_slot[0] + slot_w * i,
                    first_slot[1] + slot_h * j,
                    first_slot[2] + slot_w * i,
                    first_slot[3] + slot_h * j,
                ),
                fast=True,
                duration=0.01,
            )

            # occasional extra click, same as in from_normal_tab
            if slot_counter % random_flag == 0:
                pyautogui.click()

            pyautogui.click()
    finally:
        pyautogui.keyUp("ctrl")

    return len(window)


def from_currency_tab(currency_name):
    currency_position = locate_currency_in_currency_tab(currency_name)
    move_to(currency_position)
    move_item()


def check_normal_tab_bottom_right_corner_empty():
    empty_slots_bottom_right_corner = locate_normal_tab_empty_slots(
        row_range=(9, 12), col_range=(10, 12)
    )

    is_empty = True

    for empty_slot_bottom_right_corner in empty_slots_bottom_right_corner:
        if not empty_slot_bottom_right_corner["is_empty"]:
            is_empty = False

    return is_empty


def check_quad_tab_bottom_right_corner_empty():
    empty_slots_bottom_right_corner = locate_quad_tab_empty_slots(
        row_range=(21, 24), col_range=(22, 24)
    )

    is_empty = True

    for empty_slot_bottom_right_corner in empty_slots_bottom_right_corner:
        if not empty_slot_bottom_right_corner["is_empty"]:
            is_empty = False

    return is_empty


def locate_well_of_souls_stash():
    for stash_lock_image in IMAGE_NAMES["stash"]["well_of_souls"]:
        well_of_souls_stash_lock = locate_image(
            folder_path=FOLDER_PATHS["assets"]["images"]["stash"]["well_of_souls"],
            image_name=IMAGE_NAMES["stash"]["well_of_souls"][stash_lock_image],
            region=REGIONS["stash"]["well_of_souls"]["stash_lock"],
            confidence=0.6,
            verbose=True,
        )
        
        if well_of_souls_stash_lock:
            return well_of_souls_stash_lock

    print('unable to locate well of souls stash lock...')
    return None

# def open_well_of_souls_stash():
    