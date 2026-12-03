from functions.time import get_current_time, get_current_date


def handle_command(command):
    command = command.strip().lower()
    command = "".join(command.split())

    if any(word in command for word in [
        "시간", "몇시", "몇분"
    ]):
        return get_current_time()

    elif any(word in command for word in [
        "날짜", "며칠", "몇월"
    ]):
        return get_current_date()

    elif "안녕" in command:
        return "안녕하세요. 무엇을 도와드릴까요?"

    elif "이름" in command or "누구" in command:
        return "저는 당신의 인공지능 비서 자비스입니다."

    elif "고마워" in command or "감사" in command:
        return "언제든지 말씀해 주세요."

    return None