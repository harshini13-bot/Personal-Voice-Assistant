from datetime import datetime


def save_note(text):

    with open("notes/notes.txt", "a", encoding="utf-8") as file:

        file.write(
            f"{datetime.now()}\n{text}\n\n"
        )

    return "Your note has been saved."