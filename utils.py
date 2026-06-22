import datetime


def get_time():

    return datetime.datetime.now().strftime("%I:%M %p")


def get_date():

    return datetime.datetime.now().strftime("%d %B %Y")