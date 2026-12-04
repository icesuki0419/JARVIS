from functions.time import get_current_time, get_current_date
from functions.browser import open_website
from functions.computer import open_application
from functions.system import (
    get_battery_status,
    get_system_status,
    get_system_info
)


def handle_command(command):
    # 공백 및 문장부호 제거
    command = "".join(command.lower().split())

    for symbol in ["?", "!", ".", ",", "'", "’"]:
        command = command.replace(symbol, "")

    # 자비스 호출
    if command in ["자비스", "jarvis"]:
        return "At your service, sir."

    # 문장 앞의 호출 이름 제거
    for name in ["자비스", "jarvis"]:
        if command.startswith(name):
            command = command[len(name):]
            break

    # 웹사이트 및 프로그램 실행
    open_keywords = [
        "열어", "켜줘", "실행", "접속", "open", "launch"
    ]

    if any(word in command for word in open_keywords):

        websites = {
            "유튜브": "youtube",
            "youtube": "youtube",
            "구글": "google",
            "google": "google",
            "깃허브": "github",
            "github": "github",
            "네이버": "naver",
            "naver": "naver"
        }

        for keyword, website in websites.items():
            if keyword in command:
                return open_website(website)

        applications = {
            "계산기": "calculator",
            "calculator": "calculator",
            "메모": "notes",
            "notes": "notes",
            "vscode": "vscode",
            "비주얼스튜디오코드": "vscode",
            "파일탐색기": "files",
            "finder": "files",
            "파인더": "files",
            "explorer": "files"
        }

        for keyword, app in applications.items():
            if keyword in command:
                return open_application(app)

        return "That application is not available, sir."

    # 배터리 상태
    if any(word in command for word in [
        "배터리", "battery", "충전상태"
    ]):
        return get_battery_status()

    # 시스템 분석
    elif any(word in command for word in [
        "시스템상태", "시스템분석", "시스템진단",
        "cpu", "메모리", "systemstatus", "diagnostics"
    ]):
        return get_system_status()

    # 시스템 정보
    elif any(word in command for word in [
        "시스템정보", "운영체제", "systeminfo"
    ]):
        return get_system_info()

    # 시간 확인
    elif any(word in command for word in [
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
        "안녕", "안녕하세요", "하이",
        "hello", "hi", "hey"
    ]:
        return "Good to see you, sir. How may I assist you?"

    # 이름 확인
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