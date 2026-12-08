import time

def sleep(seconds, random_delay=False):

    if random_delay:
        time.sleep(random_delay.uniform(seconds, seconds * 2))
        return True

    time.sleep(seconds)
    return True
