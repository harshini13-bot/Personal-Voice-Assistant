import speech_recognition as sr
import pyttsx3

# Initialize Text-to-Speech Engine
engine = pyttsx3.init()

engine.setProperty("rate", 180)

voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)


def speak(text):
    """Convert text to speech."""
    engine.say(text)
    engine.runAndWait()


def listen():
    """Listen to microphone and return recognized text."""

    recognizer = sr.Recognizer()

    recognizer.energy_threshold = 250
    recognizer.dynamic_energy_threshold = True
    recognizer.pause_threshold = 0.8

    try:
        with sr.Microphone() as source:

            print("Adjusting for background noise...")
            recognizer.adjust_for_ambient_noise(source, duration=0.8)

            print("🎤 Listening...")

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

            print("Recognizing...")

            command = recognizer.recognize_google(
                audio,
                language="en-IN"
            )

            command = command.lower().strip()

            print("Recognized Command:", command)

            return command

    except sr.WaitTimeoutError:
        print("No speech detected.")
        return None

    except sr.UnknownValueError:
        print("Could not understand.")
        return None

    except sr.RequestError:
        print("Internet connection error.")
        return "ERROR"

    except Exception as e:
        print("Error:", e)
        return None