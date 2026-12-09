import pyautogui
import random
from utility.delay import sleep
from utility.config import (
    STARTING_POSITIONS,
    PIXEL_SIZES,
    FOLDER_PATHS,
    IMAGE_NAMES,
    REGIONS,
    HOTKEYS,
)
from utility.locate_image import locate_image
from utility.mouse import move_to


def locate_inventory_logo(move_mouse=True):
    logo_position = (
        REGIONS["inventory"]["main"]["logo"][0],
        REGIONS["inventory"]["main"]["logo"][1],
        REGIONS["inventory"]["main"]["logo"][0]
        + REGIONS["inventory"]["main"]["logo"][2],
        REGIONS["inventory"]["main"]["logo"][1]
        + REGIONS["inventory"]["main"]["logo"][3],
    )
    if move_mouse:    
        move_to(logo_position, duration=0.2)
        
    inventory_logo = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["inventory"]["main"],
        image_name=IMAGE_NAMES["inventory"]["main"]["logo"],
        region=REGIONS["inventory"]["main"]["logo"],
    )

    return inventory_logo


def close_inventory():
    pyautogui.hotkey(HOTKEYS["inventory"])
    sleep(0.1)

    return


def _build_inventory_cells(row_range, col_range, item_width, item_height, step):
    """All clickable slot anchors in the original column-by-column order."""
    col_stride = max(1, step * item_width)
    row_stride = max(1, step * item_height)
    return [
        (i, j)
        for i in range(col_range[0], col_range[1], col_stride)
        for j in range(row_range[0], row_range[1], row_stride)
    ]


def _randomize_grid_order(cells, band_range=(1, 3)):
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
        A.reverse()
    if random.random() < 0.5:
        B.reverse()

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


def open_inventory():
    pyautogui.hotkey(HOTKEYS["inventory"])
    sleep(0.1)


def get_inventory_empty_slots(
    col_range=(0, 12),
    row_range=(0, 5),
    full_inventory=False,
    slots_to_check=None,
    move_mouse=True,
):
    """Return a list of {"slot": (col, row), "is_empty": bool}.
    Slots are checked column by column starting from (0, 0)."""
    first_slot = STARTING_POSITIONS["inventory"]["main"]["first_slot"]
    slot_w, slot_h = PIXEL_SIZES["inventory"]["slot"]

    empty_slots = []

    if move_mouse:
        move_to(
            STARTING_POSITIONS["inventory"]["main"]["left_side_of_inventory"],
            duration=0.2,
        )

    if full_inventory:
        empty_slots = locate_image(
            folder_path=FOLDER_PATHS["assets"]["images"]["inventory"]["main"],
            image_name=IMAGE_NAMES["inventory"]["main"]["empty_slots"],
            region=REGIONS["inventory"]["main"]["area"],
            confidence=0.99,
        )

        if not empty_slots:
            print("inventory is not fully empty...")

        return empty_slots

    for i in range(col_range[0], col_range[1]):
        for j in range(row_range[0], row_range[1]):
            if slots_to_check is not None and len(empty_slots) >= slots_to_check:
                return empty_slots

            left = first_slot[0] + slot_w * i
            top = first_slot[1] + slot_h * j

            slot_region = (left, top, slot_w, slot_h)  # (left, top, width, height)

            is_empty = locate_image(
                folder_path=FOLDER_PATHS["assets"]["images"]["inventory"]["main"],
                image_name=IMAGE_NAMES["inventory"]["main"]["empty_slot"],
                region=slot_region,
            )

            empty_slots.append({"slot": (i, j), "is_empty": bool(is_empty)})
            
    if len(empty_slots) == 0:
        print('no empty slots')

    return empty_slots


def count_inventory_items(item_size=(1, 1), col_range=(0, 12), row_range=(0, 5)):
    w, h = item_size

    fit_col_range = (col_range[0], col_range[1] - w + 1)
    fit_row_range = (row_range[0], row_range[1] - h + 1)

    slots = get_inventory_empty_slots(
        col_range=fit_col_range,
        row_range=fit_row_range,
    )

    return sum(
        1
        for s in slots
        if not s["is_empty"]
        and (s["slot"][0] - col_range[0]) % w == 0
        and (s["slot"][1] - row_range[0]) % h == 0
    )


def from_inventory(
    row_range=(0, 5),
    col_range=(0, 12),
    item_size=(1, 1),
    step=1,
    starting_slot=0,  # 0 is first anchor
    max_items_to_move=None,  # None -> as many items as fit the inventory for this item size
    currency_name=None,
    full_inv_at_once=None,
    fast=True,
    band_range=(1, 3),
    move_mouse=True,
):
    print("Moving from inventory...")
    item_width, item_height = item_size

    if move_mouse:
        move_to(
            STARTING_POSITIONS["inventory"]["main"]["left_side_of_inventory"],
            duration=0.1,
        )

    if currency_name:
        currency_in_inventory_res = locate_inventory_currency(
            currency_name=currency_name
        )
        if not currency_in_inventory_res:
            print(f"{currency_name} not found in inventory...")
            return None

        sleep(0.015)
        with pyautogui.hold("ctrl"):
            sleep(0.02)
            move_to(currency_in_inventory_res["position"], duration=0.1)
            sleep(0.02)
            pyautogui.rightClick()
            sleep(0.02)

        return currency_in_inventory_res

    if full_inv_at_once:
        move_to(STARTING_POSITIONS["inventory"]["main"]["first_slot"])
        sleep(0.01)
        pyautogui.keyDown("ctrl")
        try:
            sleep(0.01)
            pyautogui.rightClick()
            sleep(0.01)
            pyautogui.rightClick()
            sleep(0.01)
        finally:
            pyautogui.keyUp("ctrl")
        sleep(0.01)
        return True

    first_slot = STARTING_POSITIONS["inventory"]["main"]["first_slot"]
    slot_w, slot_h = PIXEL_SIZES["inventory"]["slot"]

    # Only anchors where the whole item fits inside the inventory
    # (a 2x2 item can't start in the last row or last column)
    fit_col_range = (col_range[0], col_range[1] - item_width + 1)
    fit_row_range = (row_range[0], row_range[1] - item_height + 1)

    cells = _build_inventory_cells(
        fit_row_range, fit_col_range, item_width, item_height, step
    )

    # max_items_to_move is a COUNT of items; None means "all that fit"
    available = max(0, len(cells) - starting_slot)
    if max_items_to_move is None:
        max_items_to_move = available
    max_items_to_move = min(max_items_to_move, available)

    window = cells[starting_slot : starting_slot + max_items_to_move]
    if not window:
        print("No items to move or the item size is too big!")
        print(max_items_to_move)
        print(item_size)
        return None

    order = _randomize_grid_order(window, band_range)

    slot_counter = starting_slot
    random_flag = random.randint(3, 5)
    previous = None

    pyautogui.keyDown("ctrl")
    try:
        sleep(0.05)

        for i, j in order:
            slot_counter += 1

            # small human-like pause when jumping to a different row/column
            if previous is not None and previous[0] != i and previous[1] != j:
                sleep(random.uniform(0.03, 0.12))
            previous = (i, j)

            duration = 0.05
            if fast:
                duration = 0.01

            move_to(
                (
                    first_slot[0] + slot_w * i,
                    first_slot[1] + slot_h * j,
                    first_slot[2] + slot_w * i,
                    first_slot[3] + slot_h * j,
                ),
                fast=fast,
                duration=duration,
            )

            if slot_counter % random_flag == 0:
                pyautogui.click()

            pyautogui.click()
    finally:
        pyautogui.keyUp("ctrl")

    return len(window)


def get_inventory_item_slot_position(inventory_number, item_size=(1, 1)):

    row = (inventory_number * item_size[0]) // 5
    col = (inventory_number * item_size[0]) % 5

    if row + item_size[1] > 12:
        return None

    if col + item_size[0] > 5:
        return None

    crafting_item_position = (
        STARTING_POSITIONS["inventory"]["main"]["first_slot"][0]
        + PIXEL_SIZES["inventory"]["slot"][0] * row,
        STARTING_POSITIONS["inventory"]["main"]["first_slot"][1]
        + PIXEL_SIZES["inventory"]["slot"][1] * col,
        STARTING_POSITIONS["inventory"]["main"]["first_slot"][2]
        + PIXEL_SIZES["inventory"]["slot"][0] * row,
        STARTING_POSITIONS["inventory"]["main"]["first_slot"][3]
        + PIXEL_SIZES["inventory"]["slot"][1] * col,
    )

    return crafting_item_position


def select_inventory_currency(currency_name, move_mouse=True):
    image_res = locate_inventory_currency(currency_name, move_mouse)

    if image_res:
        move_to(image_res["position"])
        sleep(0.1)
        pyautogui.rightClick()
        sleep(0.1)

    return image_res


def locate_inventory_currency(currency_name, move_mouse=False, find_all=False):
    fixed_currency_name = currency_name.replace(" ", "_")
    currency = locate_image(
        folder_path=FOLDER_PATHS["assets"]["images"]["inventory"]["currencies"],
        image_name=IMAGE_NAMES["inventory"]["currencies"][fixed_currency_name],
        region=REGIONS["inventory"]["main"]["area"],
        move_mouse=move_mouse,
        find_all=find_all,
    )

    return currency


def get_inventory_currencies_positions(currency_name, move_mouse=False):

    currencies = locate_inventory_currency(
        currency_name=currency_name, move_mouse=move_mouse, find_all=True
    )

    positions = []
    if not currencies:
        print(f"unable to locate {currency_name} in inventory...")
        return positions

    for currency in currencies:
        positions.append(currency["position"])

    return positions
