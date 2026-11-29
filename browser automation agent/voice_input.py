
import speech_recognition as sr


# ==========================================
# NORMAL VOICE COMMAND
# ==========================================

def listen_to_user():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("\n🎤 Listening... Speak now!")

        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=10
            )

        except sr.WaitTimeoutError:

            print("\nNo speech detected.")

            return None

    try:

        print("\nConverting speech to text...")

        text = recognizer.recognize_google(audio)

        print("\nYou said:", text)

        return text

    except sr.UnknownValueError:

        print("\nSorry, I could not understand your voice.")

        return None

    except sr.RequestError as error:

        print("\nSpeech recognition error:", error)

        return None


# ==========================================
# LISTEN FOR STOP COMMAND DURING PROCESSING
# ==========================================

def listen_for_stop(stop_event, shutdown_event):

    recognizer = sr.Recognizer()

    try:

        with sr.Microphone() as source:

            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.3
            )

            print("\nStop-command listener activated.")

            while not stop_event.is_set() and not shutdown_event.is_set():

                try:

                    audio = recognizer.listen(
                        source,
                        timeout=1,
                        phrase_time_limit=3
                    )

                    command = recognizer.recognize_google(audio).lower().strip()

                    print("\nVoice command detected:", command)

                    if command in ["stop", "stop command", "cancel"]:

                        print("\nStopping current command...")

                        stop_event.set()

                        break

                    elif command in [
                        "close assistant",
                        "exit assistant",
                        "quit assistant"
                    ]:

                        print("\nClosing assistant...")

                        stop_event.set()
                        shutdown_event.set()

                        break

                except sr.WaitTimeoutError:

                    continue

                except sr.UnknownValueError:

                    continue

                except sr.RequestError:

                    print("\nVoice recognition service unavailable.")

                    continue

    except Exception as error:

        print("\nStop listener error:", error)
