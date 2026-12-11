from datetime import datetime


def tell_time():
    current_time = datetime.now()
    return f"The current time is {current_time.strftime('%I:%M %p')}"  #%I → hour | %M → minute | %p → AM/PM
