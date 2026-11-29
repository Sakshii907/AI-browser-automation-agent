
import pyttsx3

def speak(text):

    try:
        engine = pyttsx3.init("sapi5")

        engine.setProperty("rate", 150)
        engine.setProperty("volume", 1.0)

        print("\nAI is speaking...")

        engine.say(text)
        engine.runAndWait()

        print("\nSpeech completed!")

        engine.stop()

    except Exception as error:

        print("\nVOICE ERROR:", error)


if __name__ == "__main__":

    speak("Hello! Your AI browser assistant is working. Can you hear me?")

