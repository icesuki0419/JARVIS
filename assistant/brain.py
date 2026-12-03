from functions.commands import handle_command


def get_response(user_input):
    response = handle_command(user_input)

    if response is not None:
        return response

    return "아직 해당 질문에 답변할 수 없습니다."