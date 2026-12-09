import pyautogui
from utility.errors import PoeNotRunning


def wait_for(callback, *args, wait_attempt_threshold=300, delay=0.01, raise_error=None):
    from utility.main import locate_character_active

    for wait_attempt in range(wait_attempt_threshold):
        if wait_attempt > 0:
            print(f"Waiting attempt: {wait_attempt}")
        callback_res = callback(*args)
        if callback_res:
            return callback_res
        pyautogui.sleep(delay)

    if raise_error:
        raise raise_error(
            f"Timeout waiting for {callback.__name__}"
        )

    raise PoeNotRunning(
        f"Timeout waiting for {callback.__name__}. POE2 not running."
    )
