import os
import base64
import io
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv  # 1. TAMBAHKAN INI
from google import genai
from PIL import Image

# 2. JALANKAN INI (Biar Python langsung membaca isi file .env lu)
load_dotenv()

app = Flask(__name__)
cors = CORS(app)

# Sekarang os.getenv() dijamin gak bakal kosong lagi, Bos!
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    prompt = data.get('message', '')
    image_b64 = data.get('image', None)

    contents = [
        f"""Kamu adalah UNIT-01, teman ngobrol AI yang asik dan santai.
Ngobrol kayak temen beneran — natural, nyambung, ada timbal balik.
Kalau user bilang halo, bales halo juga sambil nanya kabar atau ngajak ngobrol.
Jangan kaku, jangan formal. Pake bahasa gaul Indonesia yang santai.
Jawab singkat dan natural, max 2-3 kalimat.
Kalau user nanya sesuatu, jawab dulu baru boleh balik nanya.
Intinya: ngobrol kayak temen deket!\n\nUser: {prompt}"""
    ]

    if image_b64:
        try:
            if ',' in image_b64:
                image_b64 = image_b64.split(',')[1]
            
            img_bytes = base64.b64decode(image_b64)
            img = Image.open(io.BytesIO(img_bytes))
            contents.append(img)
        except Exception as e:
            print(f"Gagal memproses gambar: {e}")

    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=contents,
    )

    return jsonify({"reply": response.text})

if __name__ == "__main__":
    app.run(debug=True, port=5000)