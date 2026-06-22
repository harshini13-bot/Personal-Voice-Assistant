from speech import speak,listen
from commands import execute


def start():

    speak("Hello. I am your personal voice assistant.")

    while True:

        command = listen()

        if command == "":

            continue

        status = execute(command)

        if status == False:

            break