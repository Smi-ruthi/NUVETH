
from flask import Flask, render_template, request, jsonify, Response
import os
import requests

from dotenv import load_dotenv
load_dotenv()

from chemistry_data import REACTIONS, TOPICS, answer_question

app = Flask(__name__)

GNANI_API_KEY = os.getenv("GNANI_API_KEY")
GNANI_TTS_URL = "https://api.vachana.ai/api/v1/tts/inference"


@app.get("/")
def home():
    return render_template("index.html", reactions=TOPICS)


@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "app": "NUVETH"})


@app.get("/api/reactions")
def reactions():
    return jsonify([
        {"id": r["id"], "name": r["name"]}
        for r in REACTIONS
    ])


@app.post("/api/speech")
def speech():
    data = request.get_json(silent=True) or {}
    text = str(data.get("text", "")).strip()

    if not text:
        return jsonify({"error": "No procedure steps to read."}), 400

    if len(text) > 5000:
        return jsonify({"error": "Please read a shorter section."}), 400

    if not GNANI_API_KEY:
        return jsonify({"error": "Gnani API key is not configured."}), 500

    payload = {
        "text": text,
        "voice": "Tarika",
        "model": "timbre-v3.0",
        "language": "en-IN",
        "speed": 1.0,
        "audio_config": {
            "sample_rate": 48000,
            "num_channels": 1,
            "sample_width": 2,
            "encoding": "linear_pcm",
            "container": "wav"
        }
    }

    try:
        result = requests.post(
            GNANI_TTS_URL,
            headers={"X-API-Key-ID": GNANI_API_KEY},
            json=payload,
            timeout=60
        )

        if not result.ok:
            app.logger.error(
                "Gnani TTS error: %s %s",
                result.status_code,
                result.text[:500]
            )
            return jsonify({
                "error": "Gnani speech generation failed."
            }), 502

        content_type = result.headers.get("Content-Type", "")

        if "audio" not in content_type and "octet-stream" not in content_type:
            app.logger.error(
                "Unexpected Gnani response: %s",
                result.text[:500]
            )
            return jsonify({
                "error": "Gnani returned an unexpected response format."
            }), 502

        return Response(
            result.content,
            mimetype="audio/wav",
            headers={"Cache-Control": "no-store"}
        )

    except requests.RequestException:
        app.logger.exception("Gnani connection failed")
        return jsonify({
            "error": "Could not connect to Gnani. Please try again."
        }), 502


@app.post("/api/ask")
def ask():
    data = request.get_json(silent=True) or {}
    question = str(data.get("question", "")).strip()

    if not question:
        return jsonify({
            "error": "Please enter or speak a chemistry question."
        }), 400

    return jsonify(answer_question(question))


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=True
    )
