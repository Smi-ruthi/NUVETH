# NUVETH – Chemistry Practical Notes Assistant

NUVETH is an AI-powered chemistry practical learning assistant designed to help students understand laboratory experiments through structured notes and voice narration.

It provides five curated chemistry practical tests with explanations, required chemicals, quantities, step-by-step procedures, observations, inferences, equations and precautions.

## Five Included Experiments

1. Glucose – Benedict's test for reducing sugar
2. Starch – Iodine test
3. Sodium chloride – Silver nitrate test for chloride ion
4. Ferric chloride – Potassium thiocyanate test for Fe3+
5. Copper(II) sulphate – Aqueous ammonia test for Cu2+

## Key Features

- Structured chemistry practical notes.
- Step-by-step experiment procedures.
- Voice narration using Gnani Vachana AI.
- Tarika voice with the Timbre v3.0 model.
- Voice input for asking questions.
- Text-based answers and audio narration.

## Run Locally (Windows PowerShell)

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in Chrome or Edge.

## Voice Technology

NUVETH uses the Gnani Vachana AI Text-to-Speech API with the Timbre v3.0 model and Tarika voice to convert written procedure instructions into audio.

The API key is stored securely on the Flask server using an environment variable named `GNANI_API_KEY`. It must never be exposed in frontend JavaScript or committed to GitHub.

For local development, create a `.env` file using `.env.example` and add your API key.

For deployment, configure `GNANI_API_KEY` in the hosting platform's environment variables.

## Docker Setup

NUVETH includes Docker configuration for running the application in a container.

```bash
docker compose up --build
```

## Important Safety Limitation

These are educational microscale summaries, not a replacement for the current practical manual used by a school or college. Reagent concentrations and exact quantities must match