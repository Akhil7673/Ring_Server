from flask import Flask, request, jsonify
import os
from gtts import gTTS

app = Flask(__name__)

@app.route('/')
def home():
    return "📱 Ring Server Active — Send /ring to play sound."

@app.route('/ring', methods=['POST'])
def ring():
    data = request.get_json()
    message = data.get("message", "Hey! Your phone is ringing.")
    filename = "ring.mp3"

    tts = gTTS(text=message, lang='en')
    tts.save(filename)

    # Return MP3 file URL (Render will host it statically)
    return jsonify({"status": "ok", "file": request.host_url + filename})

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 8080)))
