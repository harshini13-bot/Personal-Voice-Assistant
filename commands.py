import os
import datetime
import webbrowser
import pywhatkit
import wikipedia
import pyjokes

from weather import get_weather
from news import get_news
from notes import save_note
from logger import log_command


def execute_command(command):

    log_command(command)

    command = command.lower().strip()

    # ================= TIME =================

    if any(x in command for x in [
        "time",
        "current time",
        "what time",
        "tell me the time"
    ]):

        current_time = datetime.datetime.now().strftime("%I:%M %p")

        return f"The current time is {current_time}"

    # ================= DATE =================

    elif any(x in command for x in [
        "date",
        "today's date",
        "what is today's date",
        "tell me the date"
    ]):

        current_date = datetime.datetime.now().strftime("%d %B %Y")

        return f"Today's date is {current_date}"

    # ================= NOTEPAD =================

    elif "notepad" in command:

        os.system("notepad")

        return "Opening Notepad"

    # ================= CALCULATOR =================

    elif any(x in command for x in [
        "calculator",
        "calc"
    ]):

        os.system("calc")

        return "Opening Calculator"

    # ================= WEATHER =================

    elif "weather" in command:

        city = command.replace("weather", "").strip()

        city = city.replace("in", "").strip()

        if city == "":
            city = "Hyderabad"

        return get_weather(city)

    # ================= NEWS =================

    elif "news" in command:

        return get_news()

    # ================= NOTE =================

    elif "note" in command:

        note = command

        for word in [
           "create",
            "make",
            "save",
            "write",
            "a",
            "new",
            "note"
        ]:
            note = note.replace(word, "")
 
        note = note.strip()

        if note == "":
           return "Please tell me what to save."

        return save_note(note)
    # ================= CHROME =================

    elif any(x in command for x in [
        "chrome",
        "browser"
    ]):

        chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

        if os.path.exists(chrome_path):

            os.startfile(chrome_path)

            return "Opening Google Chrome"

        else:

            webbrowser.open("https://www.google.com")

            return "Chrome not found. Opening browser."

    # ================= GOOGLE SEARCH =================

    elif "google" in command:

        search = command

        search = search.replace("search", "")
        search = search.replace("google", "")
        search = search.strip()

        if search == "":
            webbrowser.open("https://www.google.com")
            return "Opening Google"

        pywhatkit.search(search)

        return f"Searching Google for {search}"

    # ================= YOUTUBE =================

    elif "play" in command:

        song = command.replace("play", "").strip()

        pywhatkit.playonyt(song)

        return f"Playing {song} on YouTube"

    # ================= WIKIPEDIA =================

    elif "wikipedia" in command:

        topic = command.replace("wikipedia", "").strip()

        try:

            result = wikipedia.summary(topic, sentences=2)

            return result

        except Exception:

            return "Sorry, I couldn't find anything on Wikipedia."

    # ================= JOKE =================

    elif any(x in command for x in [
        "joke",
        "funny",
        "make me laugh"
    ]):

        return pyjokes.get_joke()

    # ================= EXIT =================

    elif any(x in command for x in [
        "exit",
        "quit",
        "close assistant",
        "goodbye"
    ]):

        return "EXIT"

    # ================= UNKNOWN =================

    else:

        return "Sorry, I don't know that command."