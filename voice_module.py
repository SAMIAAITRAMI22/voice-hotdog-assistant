import os
import requests
from dotenv import load_dotenv

load_dotenv()

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

VOICE_ID = "21m00Tcm4TlvDq8ikWAM"  # Rachel

def generate_speech(text, output_path="response.mp3"):
    if not ELEVENLABS_API_KEY:
        print("⚠️ Clé ElevenLabs manquante – audio désactivé")
        return None

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

    headers = {
        "xi-api-key": ELEVENLABS_API_KEY,
        "Content-Type": "application/json",
        "Accept": "audio/mpeg"
    }

    payload = {
        "text": text,
        "model_id": "eleven_multilingual_v2",
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.75
        }
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code == 200:
            with open(output_path, "wb") as f:
                f.write(response.content)
            return output_path
        else:
            print("Erreur ElevenLabs :", response.text)
            return None
    except Exception as e:
        print("Exception ElevenLabs :", e)
        return None


def get_assistant_response(is_hotdog, confidence):
    pct = int(confidence * 100)

    if is_hotdog:
        if confidence > 0.9:
            return f"C'est clairement un hot dog 🌭 ! Confiance {pct} pour cent."
        return f"Ça ressemble à un hot dog, confiance {pct} pour cent."
    else:
        if confidence > 0.9:
            return f"Ce n'est pas un hot dog ❌. J'en suis sûr à {pct} pour cent."
        return f"Je pense que ce n'est pas un hot dog. Confiance {pct} pour cent."
