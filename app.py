from flask import Flask, render_template, request, jsonify, Response
import os
import urllib.error
import urllib.request
import json
from dotenv import load_dotenv

load_dotenv()
from chemistry_data import REACTIONS, TOPICS, answer_question

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html", reactions=TOPICS)

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "app": "NUVETH"})

@app.get("/api/reactions")
def reactions():
    return jsonify([{"id": r["id"], "name": r["name"]} for r in REACTIONS])

@app.post("/api/speech")
def speech():
    """Generate procedure audio through ElevenLabs without exposing the API key."""
    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not api_key:
        return jsonify({"error": "ElevenLabs is not configured yet. Add your API key to the server environment."}), 503

    data = request.get_json(silent=True) or {}
    text = str(data.get("text", "")).strip()
    if not text:
        return jsonify({"error": "There are no procedure steps to read."}), 400
    if len(text) > 5000:
        return jsonify({"error": "Please read a shorter section at a time."}), 400
    voice_id = os.environ.get("ELEVENLABS_NARRATION_VOICE_ID", "JBFqnCBsd6RMkjVDRZzb").strip()

    payload = json.dumps({
        "text": text,
        "model_id": os.environ.get("ELEVENLABS_MODEL_ID", "eleven_multilingual_v2"),
        "voice_settings": {"stability": 0.48, "similarity_boost": 0.78}
    }).encode("utf-8")
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128",
        data=payload,
        headers={"xi-api-key": api_key, "Content-Type": "application/json"},
        method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as result:
            audio_data = result.read()
        return Response(audio_data, mimetype="audio/mpeg", headers={"Cache-Control": "no-store"})
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        return jsonify({"error": f"ElevenLabs returned an error ({exc.code}). Check your voice ID, API key and account credits. {detail}"}), 502
    except (urllib.error.URLError, TimeoutError):
        return jsonify({"error": "Could not reach ElevenLabs. Check the server internet connection and try again."}), 502

@app.post("/api/ask")
def ask():
    data = request.get_json(silent=True) or {}
    question = str(data.get("question", "")).strip()
    if not question:
        return jsonify({"error": "Please enter or speak a chemistry question."}), 400
    return jsonify(answer_question(question))

if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
