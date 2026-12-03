from datetime import datetime


def get_current_time():
    now = datetime.now()
    return f"현재 시간은 {now.hour}시 {now.minute}분입니다."


def get_current_date():
    now = datetime.now()
    return f"오늘은 {now.year}년 {now.month}월 {now.day}일입니다."