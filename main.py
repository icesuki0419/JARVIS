from config import (
    ASSISTANT_NAME,
    VERSION,
    START_MESSAGE,
    EXIT_MESSAGE
)

from assistant.brain import get_response
from assistant.speech import speak


def main():
    print("=" * 40)
    print(f"       {ASSISTANT_NAME} SYSTEM")
    print(f"          VERSION {VERSION}")
    print("=" * 40)

    print(f"JARVIS: {START_MESSAGE}")
    speak(START_MESSAGE)

    while True:
        user_input = input("\nYOU : ").strip()

        if not user_input:
            continue

        if user_input.lower() in [
            "종료", "exit", "quit", "shutdown"
        ]:
            print(f"JARVIS: {EXIT_MESSAGE}")
            speak(EXIT_MESSAGE)
            break

        response = get_response(user_input)

        print(f"JARVIS : {response}")
        speak(response)


if __name__ == "__main__":
    main()