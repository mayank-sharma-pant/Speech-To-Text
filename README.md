# Speech-To-Text

Hindi/English call transcription with [Sarvam AI](https://www.sarvam.ai/) (`saaras:v4`). Use `transcribe.py` for a short clip, and `transcribe_call.py` for a longer recording with speaker labels.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Put your Sarvam API key in `.env`:

```
SARVAM_API_KEY=your_sarvam_api_key_here
```

Never commit `.env`.

## Short clip

Place a WAV file at `sample.wav`, then:

```bash
python transcribe.py
```

## Call recording with speakers

Pass the WAV path (defaults to `sample.wav` if omitted):

```bash
python transcribe_call.py path/to/call.wav
```

This writes JSON under `output/` and a speaker-labeled `transcript.txt`.
