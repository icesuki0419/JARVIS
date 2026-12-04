from functions.time import get_current_time, get_current_date


def handle_command(command):
    # 공백 및 문장부호 제거
    command = "".join(command.lower().split())

    for symbol in ["?", "!", ".", ",", "'", "’"]:
        command = command.replace(symbol, "")

    # 자비스 호출 확인
    if command in ["자비스", "jarvis"]:
        return "At your service, sir."

    # 문장 앞에 붙은 자비스 이름 제거
    for name in ["자비스", "jarvis"]:
        if command.startswith(name):
            command = command[len(name):]
            break

    # 시간 확인
    if any(word in command for word in [
        "몇시", "시간", "whattime", "currenttime"
    ]):
        return get_current_time()

    # 날짜 확인
    elif any(word in command for word in [
        "날짜", "며칠", "몇월", "todaysdate", "whatdate"
    ]):
        return get_current_date()

    # 기분 확인
    elif any(word in command for word in [
        "기분", "컨디션", "howareyou"
    ]):
        return "Never better, sir. All systems are running smoothly."

    # 인사
    elif command in [
        "안녕", "안녕하세요", "하이", "hello", "hi", "hey"
    ]:
        return "Good to see you, sir. How may I assist you?"

    # 이름 및 정체 확인
    elif any(word in command for word in [
        "이름", "누구", "whoareyou", "whatisyourname"
    ]):
        return "I am Jarvis, your personal artificial intelligence."

    # 감사 인사
    elif any(word in command for word in [
        "고마워", "고맙", "감사", "thankyou", "thanks"
    ]):
        return "Always a pleasure, sir."

    # 대기 상태
    elif any(word in command for word in [
        "있어", "듣고있어", "areyouthere"
    ]):
        return "At your service, sir. As always."

    return None