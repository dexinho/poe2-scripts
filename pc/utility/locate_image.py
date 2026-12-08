import pyautogui
import os
import cv2
import numpy as np
from utility.mouse import move_to
from utility.config import DISPLAY_SETTINGS, STARTING_POSITIONS


def _normalize_scales(scales):
    if scales is None:
        return (1.0,)
    if isinstance(scales, (int, float)):
        return (float(scales),)
    return tuple(float(s) for s in scales)


def _normalize_scales(scales):
    if scales is None:
        return (1.0,)
    if isinstance(scales, (int, float)):
        return (float(scales),)
    return tuple(float(s) for s in scales)


def locate_image(
    folder_path,
    image_name,
    move_mouse=False,
    region=(
        0,
        0,
        DISPLAY_SETTINGS["reference_width"],
        DISPLAY_SETTINGS["reference_height"],
    ),
    confidence=0.7,
    min_color_match=0.7,
    color_tolerance=40,
    max_mean_color_shift=20,
    scales=(1.0,),
    find_all=False,  # True -> return a list of ALL matches (empty list if none)
    debug=False,
    verbose=False,  # prints the best confidence for every call
):
    if move_mouse:
        move_to(STARTING_POSITIONS["inventory"]['main']["left_side_of_inventory"])
        pyautogui.sleep(0.05)

    image_path = os.path.join(folder_path, image_name)
    original = cv2.imread(image_path, cv2.IMREAD_COLOR)
    if original is None:
        raise FileNotFoundError(f"Image not found: {image_path}")

    screenshot = pyautogui.screenshot(region=region)
    screenshot = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

    best = {"score": -1.0, "scale": None, "loc": None}

    matches = []      # accepted matches (only used when find_all=True)
    match_boxes = []  # (x, y, w, h) in region-local coords, to avoid duplicates across scales
    max_candidates = 2000 if find_all else 200

    for scale in _normalize_scales(scales):
        if scale == 1.0:
            template = original
        else:
            template = cv2.resize(
                original,
                None,
                fx=scale,
                fy=scale,
                interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_CUBIC,
            )

        th, tw = template.shape[:2]
        if screenshot.shape[0] < th or screenshot.shape[1] < tw:
            continue

        # Flat templates have ~zero variance, which breaks TM_CCOEFF_NORMED
        if template.std() < 3:
            res = 1.0 - cv2.matchTemplate(screenshot, template, cv2.TM_SQDIFF_NORMED)
        else:
            res = cv2.matchTemplate(screenshot, template, cv2.TM_CCOEFF_NORMED)

        res = np.nan_to_num(res, nan=-1.0, posinf=-1.0, neginf=-1.0)
        _, max_val, _, max_loc = cv2.minMaxLoc(res)
        if max_val > best["score"]:
            best = {"score": float(max_val), "scale": scale, "loc": max_loc}

        ys, xs = np.where(res >= confidence)
        if len(xs) == 0:
            continue

        order = np.argsort(res[ys, xs])[::-1]
        template_i16 = template.astype(np.int16)
        template_mean = template.reshape(-1, 3).mean(axis=0)
        checked = []

        for i in order[:max_candidates]:
            x, y = int(xs[i]), int(ys[i])
            if any(
                abs(x - cx) < tw // 2 and abs(y - cy) < th // 2 for cx, cy in checked
            ):
                continue
            checked.append((x, y))

            crop = screenshot[y : y + th, x : x + tw]
            diff = np.abs(template_i16 - crop.astype(np.int16)).max(axis=2)
            color_ratio = float(np.mean(diff <= color_tolerance))
            mean_shift = float(
                np.abs(template_mean - crop.reshape(-1, 3).mean(axis=0)).max()
            )

            if color_ratio >= min_color_match and mean_shift <= max_mean_color_shift:
                if verbose:
                    print(
                        f"[locate_image] {image_name}: FOUND "
                        f"conf={res[y, x]:.3f} color={color_ratio:.2f} "
                        f"shift={mean_shift:.1f} scale={scale}"
                    )

                result = {
                    "is_found": True,
                    "position": (
                        x + region[0],
                        y + region[1],
                        x + region[0] + tw,
                        y + region[1] + th,
                    ),
                    "confidence": float(res[y, x]),
                    "color_match": color_ratio,
                    "scale": scale,
                }

                if not find_all:
                    return result

                # skip if it overlaps a match already found (e.g. at another scale)
                if any(
                    abs(x - mx) < max(tw, mw) // 2 and abs(y - my) < max(th, mh) // 2
                    for mx, my, mw, mh in match_boxes
                ):
                    continue

                match_boxes.append((x, y, tw, th))
                matches.append(result)
                continue

            if debug:
                print(
                    f"[locate_image] {image_name}: shape ok ({res[y, x]:.3f}) "
                    f"but color failed (ratio={color_ratio:.2f}, shift={mean_shift:.1f})"
                )

    if find_all:
        matches.sort(key=lambda m: m["confidence"], reverse=True)
        if verbose or debug:
            print(f"[locate_image] {image_name}: {len(matches)} match(es) found")
        return matches

    if verbose or debug:
        print(
            f"[locate_image] {image_name}: NOT FOUND "
            f"best_conf={best['score']:.3f} (needs {confidence}) "
            f"scale={best['scale']} at {best['loc']}"
        )
    return None


# def locate_image(
#     folder_path,
#     image_name,
#     confidence=0.99,
#     move_mouse=False,
#     region=(
#         0,
#         0,
#         DISPLAY_SETTINGS["reference_width"],
#         DISPLAY_SETTINGS["reference_height"],
#     ),
# ):

#     if move_mouse:
#         screen_top_position = STARTING_POSITIONS["screen"]["top"]
#         move_to(screen_top_position)
#         pyautogui.sleep(0.05)

#     image_path = os.path.join(folder_path, image_name)

#     try:
#         location = pyautogui.locateOnScreen(
#             image=image_path, region=region, confidence=confidence, grayscale=True
#         )
#         position = (
#             location[0],
#             location[1],
#             location[0] + location[2],
#             location[1] + location[3],
#         )
#         return {"is_found": True, "position": position}

#     except pyautogui.ImageNotFoundException:
#         return None
