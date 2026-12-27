import json
import os
import sys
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


root = Path(__file__).resolve().parent
load_env(root / ".env")

audio_path = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else root / "sample.wav"
if not audio_path.exists():
    raise SystemExit(f"audio file not found: {audio_path}")
output_dir = root / "output"
output_dir.mkdir(exist_ok=True)

client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

job = client.speech_to_text_job.create_job(
    model="saaras:v4",
    mode="transcribe",
    with_diarization=True,
    num_speakers=2,
)
job.upload_files(file_paths=[str(audio_path)], timeout=180.0)
job.start()
job.wait_until_complete(poll_interval=10, timeout=1800)

file_results = job.get_file_results()
if file_results["failed"]:
    raise SystemExit(file_results["failed"])

job.download_outputs(output_dir=str(output_dir))

result_path = next(output_dir.glob("*.json"))
data = json.loads(result_path.read_text())

transcript_path = root / "transcript.txt"
lines = []
diarized = data.get("diarized_transcript", {}).get("entries") or data.get(
    "diarized_transcript"
)
if isinstance(diarized, list):
    for entry in diarized:
        speaker = entry.get("speaker_id", "?")
        text = entry.get("transcript", "").strip()
        if text:
            lines.append(f"Speaker {speaker}: {text}")
else:
    lines.append(data.get("transcript", "").strip())

transcript_path.write_text("\n".join(lines) + "\n")
print(f"language: {data.get('language_code', 'unknown')}")
print(f"saved: {transcript_path}")
print(transcript_path.read_text())
