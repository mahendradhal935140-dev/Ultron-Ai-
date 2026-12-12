import os
import logging
from flask import Flask, jsonify, request, send_from_directory
from google import genai

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, static_folder=BASE_DIR)
app.config["MAX_CONTENT_LENGTH"] = 32 * 1024  # 32 KB request limit

API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")
client = genai.Client(api_key=API_KEY) if API_KEY else None

logging.basicConfig(level=os.environ.get("LOG_LEVEL", "INFO"))

@app.get("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")

@app.get("/api/health")
def health():
    return jsonify({
        "ready": client is not None,
        "model": MODEL,
        "message": "Gemini key configured" if client else "GEMINI_API_KEY is not configured"
    })

@app.post("/api/chat")
def chat():
    if client is None:
        return jsonify({"error": "Server पर GEMINI_API_KEY सेट नहीं है।"}), 503

    body = request.get_json(silent=True) or {}
    message = str(body.get("message", "")).strip()
    language = body.get("language", "hi-IN")

    if not message:
        return jsonify({"error": "पहले संदेश लिखें।"}), 400
    if len(message) > 8000:
        return jsonify({"error": "संदेश बहुत लंबा है। छोटा संदेश भेजें।"}), 400
    if language not in ("hi-IN", "en-US"):
        language = "hi-IN"

    lang_instruction = "जवाब हिंदी में दें।" if language == "hi-IN" else "Reply in English."
    prompt = (
        "You are ULTRON AI, a helpful, safe, age-appropriate personal assistant. "
        "Be clear, friendly, and concise. Do not claim to perform actions you cannot perform. "
        + lang_instruction
        + "\nUser message: " + message
    )

    try:
        result = client.interactions.create(
            model=MODEL,
            input=prompt,
            store=False,
        )
        reply = getattr(result, "output_text", None) or "माफ़ कीजिए, कोई जवाब नहीं मिला।"
        return jsonify({"reply": reply})
    except Exception:
        app.logger.exception("Gemini request failed")
        return jsonify({
            "error": "Gemini API अनुरोध असफल हुआ। API key, मॉडल और सर्वर लॉग जाँचें।"
        }), 502

if __name__ == "__main__":
    # Local development only. For deployment use: gunicorn server:app
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "5000")), debug=False)
