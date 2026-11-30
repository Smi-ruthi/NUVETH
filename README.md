# NUVETH – Chemistry Practical Notes Assistant

NUVETH is a small Flask prototype for learning five curated chemistry practical tests. It displays structured notes, quantities, a step-by-step procedure table, observations, inference, equations and precautions.

## Five included tests
1. Glucose – Benedict's test for reducing sugar
2. Starch – iodine test
3. Sodium chloride – silver nitrate test for chloride ion
4. Ferric chloride – potassium thiocyanate test for Fe3+
5. Copper(II) sulphate – aqueous ammonia test for Cu2+

## Run locally (Windows PowerShell)

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in Chrome or Edge.

## Voice behaviour
- Voice input transcribes the question into the text box; review it before submitting.
- The answer is shown in text.
- Automatic speech reads **only the experiment procedure steps**, not the full notes, principle, observations or precautions.
- The **Read steps aloud** button replays the procedure.
- Speech uses the best available English voice exposed by the browser/operating system. Voice naturalness depends on installed system voices. Chrome/Edge and a supported English voice are recommended.

## Important safety limitation
These are educational microscale summaries, not a replacement for the current practical manual used by a school or college. Reagent concentrations and exact quantities must match the institution's approved procedure. Perform experiments only under instructor supervision, use required PPE, and follow local chemical-waste instructions. NUVETH does not generate procedures for unknown or unsupported experiments.

## Sources used for the starter procedures
- NCERT, *Manual of Microscale Chemistry Laboratory Kit* (Benedict's test and halide test).
- NCERT, *Laboratory Manual Chemistry, Class XII*, Unit 11 (starch iodine test).
- University of the Philippines Diliman, *General Chemistry I Laboratory Manual* (Fe3+ thiocyanate and Cu2+ ammonia tests).


## ElevenLabs voice setup

NUVETH can generate procedure narration with ElevenLabs. The API key stays on the Flask server and is never sent to the browser. Create a `.env` file from `.env.example` and set:

- `ELEVENLABS_API_KEY`: your ElevenLabs API key
- `ELEVENLABS_NARRATION_VOICE_ID`: voice ID for clear, calm instructions
- `ELEVENLABS_CHARACTER_VOICE_ID`: voice ID for a friendly, expressive character
- `ELEVENLABS_MODEL_ID`: defaults to `eleven_v4`

Choose voice IDs from the [ElevenLabs Voice Library](https://elevenlabs.io/app/voice-library). The project loads a local `.env` file automatically. For deployment, add these as Render environment variables. For deployment, add these as Render environment variables; never commit `.env` or expose the API key in JavaScript. Each generated reading uses ElevenLabs credits.

### ElevenLabs voices

NUVETH uses ElevenLabs for spoken procedure steps. Add `ELEVENLABS_API_KEY` to your local `.env` file (or Render environment variables). The defaults are George (`JBFqnCBsd6RMkjVDRZzb`) for clear narration and Sarah (`EXAVITQu4vr4xnSDxMaL`) for a friendlier character voice. You can replace either voice ID with another voice available to your ElevenLabs account. The API key must never be committed to GitHub.
