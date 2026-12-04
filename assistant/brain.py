from functions.commands import handle_command


def get_response(user_input):
    response = handle_command(user_input)

    if response is not None:
        return response

    return (
        "I'm afraid I cannot process that request "
        "at the moment, sir."
    )