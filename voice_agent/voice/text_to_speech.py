
import os
import requests
from dotenv import load_dotenv

load_dotenv()

ELEVENLABS_SESSION = requests.Session()


def text_to_speech(text: str) -> bytes:
    api_key = (
        os.getenv("ELEVENLABS_API_KEY")
        or os.getenv("VOICE_API_KEY")
    )

    voice_id = (
        os.getenv("ELEVENLABS_VOICE_ID")
        or os.getenv("VOICE_ID")
    )

    if not api_key:
        raise RuntimeError("Missing ElevenLabs API key in .env")

    if not voice_id:
        raise RuntimeError("Missing ElevenLabs voice ID in .env")

    if not text.strip():
        return b""

    url = (
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    )

    headers = {
        "xi-api-key": api_key,
        "Content-Type": "application/json",
        "Accept": "audio/mpeg",
    }

    payload = {
        "text": text,
        "model_id": "eleven_turbo_v2_5",
        "voice_settings": {
            "stability": 0.45,
            "similarity_boost": 0.8,
            "style": 0.2,
            "use_speaker_boost": True,
        },
    }

    response = ELEVENLABS_SESSION.post(
        url,
        headers=headers,
        json=payload,
        params={"output_format": "mp3_44100_128"},
        timeout=30,
    )

    if not response.ok:
        raise RuntimeError(
            f"ElevenLabs TTS error ({response.status_code}): "
            f"{response.text[:300]}"
        )

    return response.content
