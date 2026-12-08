import pyautogui
import random
import math


def move_to(
    position,
    duration=0.05,
    fast=False,
    random_position=True,
    offset_x=(0, 0),
    offset_y=(0, 0),
):
    start_x, start_y = pyautogui.position()

    left, top, right, bottom = position

    if random_position:
        end_x = random.randint(left, right) + random.randint(offset_x[0], offset_x[1])
        end_y = random.randint(top, bottom) + random.randint(offset_y[0], offset_y[1])
    else:
        end_x = (left + right) // 2
        end_y = (top + bottom) // 2

    distance = math.hypot(end_x - start_x, end_y - start_y)

    # No need for a curve if the target is very close
    if distance < 10:
        pyautogui.moveTo(
            end_x,
            end_y,
            duration=duration,
            tween=pyautogui.easeOutQuad,
        )
        return True

    # Calculate a perpendicular direction to the movement
    dx = end_x - start_x
    dy = end_y - start_y

    perpendicular_x = -dy / distance
    perpendicular_y = dx / distance

    # Randomize the curve's strength and direction
    curve = random.uniform(0.08, 0.22) * distance
    curve *= random.choice([-1, 1])

    # Two control points create a smooth, curved path
    control1_x = start_x + dx * 0.3 + perpendicular_x * curve
    control1_y = start_y + dy * 0.3 + perpendicular_y * curve

    control2_x = start_x + dx * 0.7 + perpendicular_x * curve * 0.5
    control2_y = start_y + dy * 0.7 + perpendicular_y * curve * 0.5

    steps = max(15, int(duration * 100))

    for i in range(1, steps + 1):
        t = i / steps

        # Ease out: faster at the beginning, slower at the end
        t = 1 - (1 - t) ** 2

        # Cubic Bézier curve
        x = (
            (1 - t) ** 3 * start_x
            + 3 * (1 - t) ** 2 * t * control1_x
            + 3 * (1 - t) * t**2 * control2_x
            + t**3 * end_x
        )

        y = (
            (1 - t) ** 3 * start_y
            + 3 * (1 - t) ** 2 * t * control1_y
            + 3 * (1 - t) * t**2 * control2_y
            + t**3 * end_y
        )
        
        old_pause = pyautogui.PAUSE

        if fast:
            pyautogui.PAUSE = 0.003

        pyautogui.moveTo(round(x), round(y))
        pyautogui.sleep(duration / steps)

        pyautogui.PAUSE = old_pause

    return (end_x, end_y)
