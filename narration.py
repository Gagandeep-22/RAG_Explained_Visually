"""Gemini speech for the final cut. No network requests on import or cache hits."""
import base64
import hashlib
import io
import json
import os
from pathlib import Path
import time
import urllib.error
import urllib.request
import wave

import numpy as np

MODEL = 'gemini-3.8-flash-tts'
API = 'https://generativelanguage.googleapis.com/v1beta/interactions'
VOICES = {'O': 'Achird', 'Z': 'Leda'}
PERSONA = {
    'Achird': 'Youthful male host, curious, conversational, warm and lightly comedic.',
    'Leda': 'Youthful female mentor, bright, clear and playful, with dry comic timing.',
}
DIRECTIONS = {
    'It used a very confident font.':'Deliver dryly with a hint of embarrassment.',
    "He's using my card, isn't he?":'Resigned, playful sigh.',
    "Obscure. That's a dragon.":'Surprised, pause after Obscure.',
}
def script(voice, line, direction):
    style = PERSONA[voice] + ' Natural English at a lively, clear pace. ' + direction
    return {
        'model': MODEL,
        'input': [{'type': 'user_input', 'content': [{
            'type': 'text', 'text': line,
            'annotations': [{'type': 'speech_metadata', 'style': style}]
        }]}],
        'response_format': {'type': 'audio', 'mime_type': 'audio/wav', 'sample_rate': 24000},
        'generation_config': {'speech_config': [{'voice': voice}]}
    }

def request_audio(body):
    key = os.getenv('GEMINI_API_KEY', '').strip()
    if not key:
        raise SystemExit('Set GEMINI_API_KEY in environment/.env and run with uv run --env-file environment/.env episode.py --gemini')
    req = urllib.request.Request(API, data=body, headers={
        'Content-Type': 'application/json', 'x-goog-api-key': key
    })
    try:
        with urllib.request.urlopen(req, timeout=120) as response:
            result = json.load(response)
    except urllib.error.HTTPError as e:
        hint = {429: 'Wait for rate limits or quota to reset.', 403: 'Check API access and billing.',
                400: 'Check the API key and TTS request.', 404: 'Check TTS model availability.'}
        raise SystemExit(f'Gemini returned HTTP {e.code}. {hint.get(e.code, "")} Rerun to resume from saved takes.') from None
    except (OSError, ValueError):
        raise SystemExit('Gemini connection or response failed. Rerun to resume from saved takes.') from None
    audio = [part['data'] for step in result.get('steps', []) if step.get('type') == 'model_output'
             for part in step.get('content', []) if part.get('type') == 'audio' and part.get('data')]
    if len(audio) != 1:
        raise SystemExit('Expected one spoken WAV from Gemini. Nothing was cached for this line.')
    return base64.b64decode(audio[0], validate=True)

def validate(data):
    with wave.open(io.BytesIO(data), 'rb') as w:
        if (w.getnchannels(), w.getsampwidth(), w.getframerate()) != (1, 2, 24000):
            raise ValueError('Unexpected Gemini WAV format')
        samples = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2')
        if len(samples) != w.getnframes() or len(samples) < 1200 or not np.any(np.abs(samples.astype(float)) > 400):
            raise ValueError('Silent, incomplete or empty take')

def take(voice, line, direction=None):
    direction = direction or DIRECTIONS.get(line, 'Ask naturally.' if line.endswith('?') else 'Speak to your co-host.')
    spoken = line.replace('RAG','rag')
    body = json.dumps(script(voice, spoken, direction), sort_keys=True).encode()
    path = Path('voices') / (hashlib.sha256(body).hexdigest()[:24] + '.wav')
    path.parent.mkdir(exist_ok=True)
    if path.is_file():
        validate(path.read_bytes())
        return path
    print('Recording', voice, path, line, flush=True)
    data = request_audio(body)
    validate(data)
    temp = path.with_suffix('.tmp.wav')
    temp.write_bytes(data)
    temp.replace(path)
    time.sleep(6.2)
    return path
