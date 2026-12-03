from config import (
    ASSISTANT_NAME,
    VERSION,
    START_MESSAGE,
    EXIT_MESSAGE
)

from assistant.brain import get_response


def main():
    print("=" * 40)
    print(f"       {ASSISTANT_NAME} SYSTEM")
    print(f"          VERSION {VERSION}")
    print("=" * 40)

    print(f"JARVIS: {START_MESSAGE}")

    while True:
        user_input = input("\nYOU: ").strip()

        if not user_input:
            continue

        if user_input.lower() in ["종료", "exit", "quit"]:
            print(f"JARVIS: {EXIT_MESSAGE}")
            break

        response = get_response(user_input)
        print(f"JARVIS: {response}")


if __name__ == "__main__":
    main()