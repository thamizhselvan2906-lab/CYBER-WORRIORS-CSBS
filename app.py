import os
import requests
from flask import Flask, request, jsonify, render_template
from groq import Groq
from dotenv import load_dotenv
from ibm_watsonx_ai.foundation_models import Model

load_dotenv()

app = Flask(__name__)

# ==============================
# API KEYS
# ==============================

groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
HF_API_KEY = os.getenv("HF_API_KEY")
WATSONX_API_KEY = os.getenv("WATSONX_API_KEY")
WATSONX_PROJECT_ID = os.getenv("WATSONX_PROJECT_ID")
WATSONX_URL = os.getenv("WATSONX_URL")

# ==============================
# HOME PAGE
# ==============================

@app.route("/")
def home():
    return render_template("index.html")

# ======================================================
# 1️⃣ GROQ – Conversational AI Farming Assistant
# ======================================================

@app.route("/ask", methods=["POST"])
def ask_ai():
    data = request.json
    query = data.get("query")

    response = groq_client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "system", "content": "You are an expert agricultural advisor. Provide practical step-by-step advice."},
            {"role": "user", "content": query}
        ],
        temperature=0.6
    )

    return jsonify({
        "response": response.choices[0].message.content
    })

# ======================================================
# 2️⃣ HUGGING FACE – Crop Disease Detection
# ======================================================

@app.route("/detect", methods=["POST"])
def detect_disease():
    file = request.files["image"]

    API_URL = "https://api-inference.huggingface.co/models/linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification"
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}

    response = requests.post(
        API_URL,
        headers=headers,
        data=file.read()
    )

    return jsonify(response.json())

# ======================================================
# 3️⃣ WATSONX – Market & Risk Analysis
# ======================================================

@app.route("/analyze", methods=["POST"])
def analyze_market():
    data = request.json
    crop = data.get("crop")
    location = data.get("location")
    season = data.get("season")

    prompt = f"""
    Provide structured analysis for:
    Crop: {crop}
    Location: {location}
    Season: {season}

    Include:
    - Market demand outlook
    - Climate risk factors
    - Yield prediction insight
    - Price volatility risk
    - Recommendation summary
    """

    model = Model(
        model_id="ibm/granite-13b-chat-v2",
        params={"decoding_method": "greedy", "max_new_tokens": 500},
        credentials={
            "apikey": WATSONX_API_KEY,
            "url": WATSONX_URL
        },
        project_id=WATSONX_PROJECT_ID
    )

    response = model.generate_text(prompt)

    return jsonify({
        "analysis": response
    })

# ==============================
# RUN APP
# ==============================

if __name__ == "__main__":
    app.run(debug=True)