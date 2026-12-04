import speech_recognition as sr

from config import (
    VOICE_INPUT_LANGUAGE,
    VOICE_TIMEOUT,
    VOICE_PHRASE_LIMIT,
    VOICE_PAUSE_THRESHOLD
)

recognizer = sr.Recognizer()
recognizer.pause_threshold = VOICE_PAUSE_THRESHOLD


def listen(language=VOICE_INPUT_LANGUAGE):
    try:
        with sr.Microphone() as source:
            print("[SYSTEM] Calibrating microphone...")

            recognizer.adjust_for_ambient_noise(
                source, duration=0.5
            )

            print("[JARVIS] Listening...")

            audio = recognizer.listen(
                source,
                timeout=VOICE_TIMEOUT,
                phrase_time_limit=VOICE_PHRASE_LIMIT
            )

        print("[SYSTEM] Processing voice...")

        text = recognizer.recognize_google(
            audio,
            language=language
        )

        print(f"YOU: {text}")
        return text

    except sr.WaitTimeoutError:
        print("[SYSTEM] No voice detected.")

    except sr.UnknownValueError:
        print("[SYSTEM] Voice not recognized.")

    except sr.RequestError as error:
        print(f"[NETWORK ERROR] {error}")

    except Exception as error:
        print(f"[MIC ERROR] {error}")

    return None


if __name__ == "__main__":
    listen()