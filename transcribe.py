import os
from pathlib import Path

from sarvamai import SarvamAI


def load_env(path: Path) -> None:
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())


load_env(Path(__file__).with_name(".env"))

client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

with open(Path(__file__).with_name("sample.wav"), "rb") as audio:
    response = client.speech_to_text.transcribe(
        file=audio,
        model="saaras:v4",
        mode="transcribe",
    )

print(response.transcript)
