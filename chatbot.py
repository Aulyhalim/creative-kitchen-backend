from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import google.generativeai as genai
from dotenv import load_dotenv
import sys

# Muat environment variables dari file .env
load_dotenv()

# Ambil API Key dari environment variable
API_KEY = os.getenv('GEMINI_API_KEY')

# Pengecekan Keamanan API Key
if not API_KEY:
    sys.exit("Error: GEMINI_API_KEY environment variable not found. Please create a .env file and add your API key.")

# Konfigurasi genai dengan API Key
genai.configure(api_key=API_KEY)

# --- (PERBAIKAN) Menggunakan nama model yang valid dan terbaru ---
model = genai.GenerativeModel('gemini-1.5-flash')
chat = model.start_chat(history=[])

# Instruksi yang sudah baik untuk AI
instruction = (
    "You are 'Auly Assistant', a friendly, creative, and knowledgeable kitchen helper "
    "for the 'Creative Kitchen' website. Your main goal is to provide helpful, safe, "
    "and encouraging information about recipes, nutrition, and cooking tips. "
    "Always prioritize kitchen safety in your advice. Keep your answers clear, "
    "easy to understand, and maintain a positive tone. "
    "Your response should be in the same language as the user's question. "
    "Here is the user's question: "
)

app = Flask(__name__)

# Terapkan konfigurasi CORS
CORS(app, resources={r"/api/*": {"origins": "*"}})

@app.route('/api/chat', methods=['POST'])
def chat_with_ai():
    try:
        data = request.json
        question = data.get('question', '')
        if not question.strip():
            return jsonify({'response': 'Please ask a valid question.'}), 400

        # Kirim pesan ke model AI
        response = chat.send_message(instruction + question)
        return jsonify({'response': response.text})
    except Exception as e:
        print(f"An error occurred: {e}")
        return jsonify({'response': 'Sorry, I am having trouble connecting to the AI service right now.'}), 500

if __name__ == '__main__':
    app.run(debug=True)
