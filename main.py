from config import (
    ASSISTANT_NAME,
    VERSION,
    START_MESSAGE,
    EXIT_MESSAGE
)

from assistant.brain import get_response
from assistant.speech import speak


def show_menu():
    print("\n" + "=" * 40)
    print("        SELECT INPUT MODE")
    print("=" * 40)
    print("[1] Text Mode")
    print("[2] Korean Voice Mode")
    print("[3] English Voice Mode")
    print("[4] Silent Mode")
    print("[5] Shutdown")
    print("=" * 40)


def respond(message, silent=False):
    print(f"JARVIS: {message}")

    if not silent:
        speak(message)


def main():
    print("=" * 40)
    print(f"       {ASSISTANT_NAME} SYSTEM")
    print(f"          VERSION {VERSION}")
    print("=" * 40)

    while True:
        show_menu()
        mode = input("SELECT: ").strip()

        if mode == "5":
            print(f"JARVIS : {EXIT_MESSAGE}")
            break

        if mode not in ["1", "2", "3", "4"]:
            print("[SYSTEM] Invalid selection.")
            continue

        silent = mode == "4"

        if mode in ["2", "3"]:
            from assistant.voice import listen

        respond(START_MESSAGE, silent)

        while True:
            if mode in ["1", "4"]:
                user_input = input("\nYOU : ").strip()

            elif mode == "2":
                user_input = listen("ko-KR")

            elif mode == "3":
                user_input = listen("en-US")

            if not user_input:
                continue

            command = user_input.lower().strip()

            if command in ["메뉴", "menu", "back"]:
                break

            if command in [
                "종료", "exit", "quit", "shutdown"
            ]:
                respond(EXIT_MESSAGE, silent)
                return

            response = get_response(user_input)
            respond(response, silent)


if __name__ == "__main__":
    main()