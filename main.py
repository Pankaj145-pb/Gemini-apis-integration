# main.py
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from google import genai
from google.genai import types
from dotenv import load_dotenv
import wave
import os
import base64

load_dotenv()

app = FastAPI()

# ---------- Config ----------

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY not set in environment")

client = genai.Client(api_key=GEMINI_API_KEY)

# ---------- Utility: write WAV ----------

def save_wave_file(filename: str, pcm: bytes, channels: int = 1,
                   rate: int = 24000, sample_width: int = 2) -> None:
    """
    Save raw PCM data to a WAV file.
    - channels: 1 = mono
    - rate: sample rate in Hz
    - sample_width: bytes per sample (2 = 16-bit)
    """
    with wave.open(filename, "wb") as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(sample_width)
        wf.setframerate(rate)
        wf.writeframes(pcm)

# ---------- Request model ----------

class TTSRequest(BaseModel):
    text: str

# ---------- Route ----------

@app.post("/text-to-speech")
def synthesize_speech(request: TTSRequest):
    try:
        # ✅ FIXED: Plain text only, NO instructions/prompting
        response = client.models.generate_content(
            model="gemini-2.5-flash-preview-tts",
            contents=request.text,  # ← Just the text to speak
            config=types.GenerateContentConfig(
                response_modalities=["AUDIO"],
                speech_config=types.SpeechConfig(
                    voice_config=types.VoiceConfig(
                        prebuilt_voice_config=types.PrebuiltVoiceConfig(
                            voice_name="Kore",
                        )
                    )
                ),
            ),
        )

        # Extract raw PCM bytes
        raw_pcm = response.candidates[0].content.parts[0].inline_data.data

        if not raw_pcm:
            raise HTTPException(status_code=400, detail="No audio data returned")

        # Write to WAV file
        out_filename = "recordings/out.wav"
        save_wave_file(out_filename, raw_pcm)

        return FileResponse(
            path=out_filename,
            media_type="audio/wav",
            filename="speech.wav",
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

