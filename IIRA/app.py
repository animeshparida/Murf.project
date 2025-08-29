from flask import Flask, request, jsonify
from twilio.twiml.voice_response import VoiceResponse
from twilio.rest import Client
import requests

app = Flask(__name__)

# --- Twilio Config ---
TWILIO_ACCOUNT_SID = "your_twilio_sid"
TWILIO_AUTH_TOKEN = "your_twilio_auth_token"
TWILIO_PHONE_NUMBER = "+1234567890"  # Twilio number
YOUR_PHONE_NUMBER = "+91xxxxxxxxxx"  # Your phone number

# --- Murf AI Config ---
MURF_API_KEY = "your_murf_api_key"
MURF_API_URL = "https://api.murf.ai/v1/speech/generate"

client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

@app.route("/start-call", methods=["POST"])
def start_call():
    data = request.get_json()
    service = data.get("service", "healthcare")

    call = client.calls.create(
        to=YOUR_PHONE_NUMBER,
        from_=TWILIO_PHONE_NUMBER,
        url="http://your-server.com/ivr-response?service=" + service
    )

    return jsonify({"message": f"Call started for {service} service.", "call_sid": call.sid})


@app.route("/ivr-response", methods=["POST", "GET"])
def ivr_response():
    service = request.args.get("service", "healthcare")

    # Sample Murf AI voice generation (text-to-speech)
    murf_text = f"Welcome to the Smart IVR System. You have selected {service}. Please follow the instructions."
    headers = {"Authorization": f"Bearer {MURF_API_KEY}"}
    payload = {"voiceId": "en-US-1", "text": murf_text}

    murf_res = requests.post(MURF_API_URL, headers=headers, json=payload)

    # Get audio URL from Murf response
    audio_url = murf_res.json().get("audioUrl", "https://example.com/fallback.mp3")

    response = VoiceResponse()
    response.play(audio_url)

    return str(response)


if __name__ == "__main__":
    app.run(debug=True)
