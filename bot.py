import os
import requests
from flask import Flask, request, jsonify
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
API_KEY_GEMINI = os.getenv("GEMINI_API_KEY")

# NOMOR PSIKOLOG MANUSIA (Ganti dengan nomor aslinya)
# Format: https://wa.me/628xxx
LINK_PSIKOLOG = "https://wa.me/628123456789"

@app.route('/', methods=['GET'])
def home():
    return "✅ Otak AI Psikolog Aktif & Siap Menerima Pesan."

@app.route('/tanya', methods=['POST'])
def tanya():
    data = request.json
    user_input = data.get('pesan', '').lower()

    # 1. FITUR RUJUKAN LANGSUNG
    # Jika user butuh manusia, AI memberikan jalan pintas
    keywords_ahli = ['psikolog', 'konsultasi', 'ahli', 'dokter', 'profesional']
    if any(key in user_input for key in keywords_ahli):
        balasan = (
            "Aku mengerti kamu butuh bantuan lebih lanjut. 😊\n\n"
            "Kamu bisa langsung chat dengan Psikolog ahli kami di sini:\n"
            f"{LINK_PSIKOLOG}\n\n"
            "Jangan ragu ya, mereka sangat terbuka untuk membantumu."
        )
        return jsonify({"jawaban": balasan})

    # 2. PROSES CURHAT DENGAN AI (GEMINI)
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY_GEMINI}"
    payload = {
        "contents": [{"parts": [{"text": user_input}]}],
        "systemInstruction": {
            "parts": [{"text": "Kamu adalah Sahabat Psikolog. Balas curhatan dengan sangat empati, gunakan bahasa Indonesia santai (aku-kamu), dan berikan dukungan moral yang hangat."}]
        }
    }

    try:
        res = requests.post(url, json=payload)
        jawaban_ai = res.json()['candidates'][0]['content']['parts'][0]['text']
    except:
        jawaban_ai = "Aku di sini mendengarkanmu. Ceritakan saja apa yang kamu rasakan pelan-pelan."

    return jsonify({"jawaban": jawaban_ai})

if __name__ == '__main__':
    app.run(port=5000)