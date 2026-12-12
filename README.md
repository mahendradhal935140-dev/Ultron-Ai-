# ULTRON AI — Full Project

Hindi + English Gemini assistant with a JARVIS-inspired blue interface.

## Files
- `server.py`: Flask backend; keeps the Gemini API key on the server.
- `index.html`: mobile-friendly chat interface, browser speech input/output.
- `requirements.txt`: Python dependencies.
- `Procfile`: deployment start command.
- `.env.example`: environment-variable template (never upload a real key).

## Deploy (recommended for Android-only setup)
1. Create a new Python web service on a trusted hosting provider that supports Flask.
2. Upload/extract this project folder.
3. Set environment variables in the host's **Secrets / Environment Variables** settings:
   - `GEMINI_API_KEY` = your Gemini API key
   - `GEMINI_MODEL` = `gemini-3.8-flash`
4. Build/install command: `pip install -r requirements.txt`
5. Start command: `gunicorn --bind 0.0.0.0:$PORT server:app`
6. Open the deployed HTTPS URL on Android Chrome.

## Security
- Do not paste your API key into `index.html`, chat messages, screenshots, or public repositories.
- If a key was ever shared in a chat or screenshot, revoke it and create a new one.
- Keep the service private while testing; use hosting-provider secret settings.
- `debug=False` is used. The built-in Flask server is for local testing only.

## Voice notes
Speech recognition and speech synthesis depend on Android Chrome and installed system voices.
The app requests a low-pitch, slower browser voice, but cannot guarantee a particular deep male voice.
This is a web app project, not a compiled Android APK. APK packaging is a separate later step.
