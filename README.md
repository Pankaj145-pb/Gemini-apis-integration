# Gemini API Text-to-Speech Integration

This is a FastAPI application that integrates with Google's Gemini API to convert text to speech using the Gemini 2.0 Flash TTS model.

## Features

- Text-to-speech synthesis using Gemini API
- Returns audio as WAV file
- Uses "Kore" voice

## Setup

1. **Clone or download the project.**

2. **Install dependencies:**
   ```bash
   pip install fastapi uvicorn pydantic python-dotenv google-genai
   ```

3. **Set up environment variables:**
   - Create a `.env` file in the root directory.
   - Add your Gemini API key:
     ```
     GEMINI_API_KEY=your_gemini_api_key_here
     ```

4. **Run the application:**
   ```bash
   uvicorn main:app --reload
   ```

The server will start on `http://127.0.0.1:8000`.

## Usage

Send a POST request to `/text-to-speech` with JSON payload:

```json
{
  "text": "Hello, world!"
}
```

The response will be a WAV audio file.

### Example using curl:

```bash
curl -X POST "http://127.0.0.1:8000/text-to-speech" \
     -H "Content-Type: application/json" \
     -d '{"text": "Have a wonderful day!"}' \
     --output speech.wav
```

## API Documentation

Once the server is running, visit `http://127.0.0.1:8000/docs` for interactive API documentation provided by FastAPI.

## Notes

- The application uses the preview TTS model `gemini-2.0-flash-exp`.
- Audio is generated in mono, 24kHz, 16-bit PCM format.
- Temporary WAV files are created in the working directory.