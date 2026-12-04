import re
import asyncio
import platform
import subprocess
import tempfile
from pathlib import Path

import edge_tts

from config import (
    VOICE_MODEL,
    VOICE_RATE,
    VOICE_PITCH,
    VOICE_FILTER
)


async def generate_voice(text, output):

    # sir 앞의 쉼표와 불필요한 멈춤 제거
    text = re.sub(
        r"[,;:]\s+sir\b",
        " sir",
        text,
        flags=re.IGNORECASE
    )

    communicate = edge_tts.Communicate(
        text,
        VOICE_MODEL,
        rate=VOICE_RATE,
        pitch=VOICE_PITCH
    )

    await communicate.save(str(output))


def speak(text):
    try:
        with tempfile.TemporaryDirectory() as folder:
            original = Path(folder) / "original.mp3"
            processed = Path(folder) / "processed.mp3"

            # AI 음성 생성
            asyncio.run(generate_voice(text, original))

            # 기계음 효과 적용
            subprocess.run(
                [
                    "ffmpeg", "-y",
                    "-i", str(original),
                    "-af", VOICE_FILTER,
                    str(processed)
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.PIPE,
                check=True
            )

            # 운영체제별 음성 재생
            if platform.system() == "Darwin":
                subprocess.run(
                    ["afplay", str(processed)],
                    check=True
                )
            else:
                subprocess.run(
                    [
                        "ffplay", "-nodisp",
                        "-autoexit", str(processed)
                    ],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    check=True
                )

    except Exception as error:
        print(f"[VOICE ERROR] {error}")


if __name__ == "__main__":
    from config import START_MESSAGE

    speak(START_MESSAGE)