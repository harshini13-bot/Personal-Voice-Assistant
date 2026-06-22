from datetime import datetime


def log_command(command):

    with open("logs/commands.log", "a", encoding="utf-8") as file:

        file.write(
            f"{datetime.now()} : {command}\n"
        )