import os
import queue
import threading
import time

import av
import numpy as np
import requests
from dotenv import load_dotenv
from streamlit_webrtc import AudioProcessorBase

from graph import get_receptionist_response
from voice.text_to_speech import text_to_speech

load_dotenv()

SAMPLE_RATE = 16000
# This is end-of-utterance silence detection, not a fixed recording duration.
END_OF_SPEECH_SILENCE = 0.8
VOICE_RMS_THRESHOLD = 450


def transcribe_audio(pcm_audio: bytes) -> str:
    """Send a completed speech segment to Deepgram and return its transcript."""
    api_key = os.getenv("DEEPGRAM_API_KEY")
    if not api_key:
        raise RuntimeError("Missing DEEPGRAM_API_KEY in .env")

    language = os.getenv("DEEPGRAM_LANGUAGE", "en")
    params = {
        "model": "nova-3",
        "smart_format": "true",
        "punctuate": "true",
        "encoding": "linear16",
        "sample_rate": str(SAMPLE_RATE),
        "channels": "1",
        "language": language,
    }
    url = "https://api.deepgram.com/v1/listen"
    headers = {
        "Authorization": f"Token {api_key}",
        "Content-Type": "audio/raw",
    }

    response = requests.post(
        url, params=params, headers=headers, data=pcm_audio, timeout=45
    )
    if not response.ok:
        raise RuntimeError(
            f"Deepgram STT error ({response.status_code}): {response.text[:500]}"
        )

    result = response.json()
    try:
        transcript = result["results"]["channels"][0]["alternatives"][0]["transcript"]
        return transcript.strip()
    except (KeyError, IndexError, TypeError):
        return ""


class LiveVoiceProcessor(AudioProcessorBase):
    """
    Receives microphone frames continuously.
    Voice is segmented automatically when a short silence is detected.
    A background worker handles STT -> LangGraph -> TTS so the audio callback
    remains lightweight.
    """

    def __init__(self):
        self._audio_queue = queue.Queue()
        self._audio_resampler = av.AudioResampler(
            format="s16", layout="mono", rate=SAMPLE_RATE
        )
        self._lock = threading.Lock()
        self._events = []
        self._audio_responses = []
        self._history = []

        self._recording = False
        self._speech_buffer = []
        self._silence_seconds = 0.0

        self._worker = threading.Thread(target=self._process_audio, daemon=True)
        self._worker.start()

    def recv(self, frame: av.AudioFrame) -> av.AudioFrame:
        try:
            converted_frames = self._audio_resampler.resample(frame)
            if converted_frames is None:
                return frame
            if not isinstance(converted_frames, list):
                converted_frames = [converted_frames]

            for audio_frame in converted_frames:
                samples = audio_frame.to_ndarray().reshape(-1).astype(np.int16)
                if samples.size == 0:
                    continue

                pcm = samples.astype("<i2", copy=False).tobytes()
                frame_seconds = samples.size / SAMPLE_RATE
                rms = float(np.sqrt(np.mean(samples.astype(np.float32) ** 2)))

                if rms >= VOICE_RMS_THRESHOLD:
                    self._recording = True
                    self._silence_seconds = 0.0
                    self._speech_buffer.append(pcm)

                elif self._recording:
                    self._speech_buffer.append(pcm)
                    self._silence_seconds += frame_seconds

                    if self._silence_seconds >= END_OF_SPEECH_SILENCE:
                        completed_audio = b"".join(self._speech_buffer)
                        self._speech_buffer = []
                        self._recording = False
                        self._silence_seconds = 0.0

                        # Ignore very short accidental sounds.
                        if len(completed_audio) >= int(SAMPLE_RATE * 2 * 0.35):
                            self._audio_queue.put(completed_audio)

        except Exception as exc:
            self._add_event("error", message=f"Microphone processing error: {exc}")

        return frame

    def _add_event(self, event_type, **kwargs):
        with self._lock:
            self._events.append({"type": event_type, **kwargs})
            # Keep the in-memory transcript bounded.
            self._events = self._events[-100:]

    def get_events(self):
        with self._lock:
            return list(self._events)

    def get_audio_responses(self):
        with self._lock:
            audio = list(self._audio_responses)
            self._audio_responses.clear()
            return audio

    def _process_audio(self):
        while True:
            pcm_audio = self._audio_queue.get()
            try:
                transcript = transcribe_audio(pcm_audio)
                if not transcript:
                    continue

                self._add_event("guest", text=transcript)

                response_text = get_receptionist_response(
                    transcript,
                    conversation_history=self._history,
                )
                response_text = str(response_text).strip()

                self._history.append({"role": "user", "content": transcript})
                self._history.append({"role": "assistant", "content": response_text})
                self._history = self._history[-20:]

                self._add_event("assistant", text=response_text)

                audio_bytes = text_to_speech(response_text)
                with self._lock:
                    self._audio_responses.append(audio_bytes)

            except Exception as exc:
                self._add_event("error", message=str(exc))
            finally:
                self._audio_queue.task_done()

