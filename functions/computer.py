import platform
import subprocess


SYSTEM = platform.system()

# 실행을 허용할 프로그램 목록
APPLICATIONS = {
    "calculator": {
        "Darwin": ["open", "-a", "Calculator"],
        "Windows": ["calc.exe"]
    },
    "notes": {
        "Darwin": ["open", "-a", "Notes"],
        "Windows": ["notepad.exe"]
    },
    "vscode": {
        "Darwin": ["open", "-a", "Visual Studio Code"],
        "Windows": ["code"]
    },
    "files": {
        "Darwin": ["open", "."],
        "Windows": ["explorer.exe"]
    }
}


def open_application(name):
    app = APPLICATIONS.get(name)

    if app is None:
        return "Application not found, sir."

    command = app.get(SYSTEM)

    if command is None:
        return "This system is not supported, sir."

    try:
        subprocess.Popen(command)

        return f"Opening {name}, sir."

    except Exception:
        return f"Unable to open {name}, sir."