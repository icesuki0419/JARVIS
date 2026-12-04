ASSISTANT_NAME = "JARVIS"
VERSION = "0.6"
LANGUAGE = "ko-KR"
RESPONSE_LANGUAGE = "en-US"

# 음성 설정
VOICE_MODEL = "en-US-EricNeural"
VOICE_RATE = "+15%"
VOICE_PITCH = "-3Hz"

# B 버전 음성 효과
VOICE_FILTER = (
    "highpass=f=100,"
    "lowpass=f=3500,"
    "aecho=0.8:0.85:35:0.18,"
    "acompressor=threshold=0.1:ratio=3"
)

# 부팅 대사
START_MESSAGE = (
    "Allow me to introduce myself, I'm Jarvis, "
    "a virtual artificial intelligence importing "
    "all preferences from home interface. "
    "Systems are now fully operational."
)

EXIT_MESSAGE = "Shutting down. Until next time, sir."

VOICE_INPUT_LANGUAGE = "ko-KR"
VOICE_TIMEOUT = 5
VOICE_PHRASE_LIMIT = 10
VOICE_PAUSE_THRESHOLD = 0.8