from datetime import datetime


def get_current_time():
    now = datetime.now()
    current_time = now.strftime("%I:%M %p").lstrip("0")

    return f"The current time is {current_time}, sir."


def get_current_date():
    now = datetime.now()

    weekdays = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ]

    months = [
        "January", "February", "March",
        "April", "May", "June",
        "July", "August", "September",
        "October", "November", "December"
    ]

    weekday = weekdays[now.weekday()]
    month = months[now.month - 1]

    return (
        f"Today is {weekday}, "
        f"{month} {now.day}, {now.year}, sir."
    )