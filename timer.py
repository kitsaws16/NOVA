import threading
import time

def set_timer(amount, unit, on_complete=None):

    conversions = {
        "seconds": 1,
        "second": 1,
        "minutes": 60,
        "minute": 60,
        "hours": 3600,
        "hour": 3600
    }

    unit = unit.lower()

    if unit not in conversions:
        return "I don't recognise that time unit."

    duration = amount * conversions[unit]

    def timer_finished():
        time.sleep(duration)

        if on_complete:
            on_complete("WAKE UPPP! Your timer has finished!")

    threading.Thread(
        target=timer_finished,
        daemon=True
    ).start()

    return f"Timer set for {amount} {unit}."