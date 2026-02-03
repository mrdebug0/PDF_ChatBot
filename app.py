import os
import requests
from flask import Flask, render_template, request, jsonify
from PyPDF2 import PdfReader
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# reads pdf
def extract_text_from_pdf(path):
    text = ""
    reader = PdfReader(path)
    for page in reader.pages:
        text += page.extract_text() or ""
    return text


def ask_openrouter(question, context):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost",
        "X-Title": "PDF Chatbot"
    }

    prompt = f"""
Answer ONLY using the document below.
If the answer is not found, say:
"I could not find this information in the document."

DOCUMENT:
{context}

QUESTION:
{question}
"""

    payload = {
        "model": "meta-llama/llama-3-8b-instruct",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }

    response = requests.post(url, headers=headers, json=payload)
    data = response.json()

    if "choices" not in data:
        return f"API Error: {data}"

    return data["choices"][0]["message"]["content"]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    pdf = request.files["pdf"]
    question = request.form["question"]

    os.makedirs("uploads", exist_ok=True)
    path = os.path.join("uploads", pdf.filename)
    pdf.save(path)

    text = extract_text_from_pdf(path)
    answer = ask_openrouter(question, text)

    return jsonify({"answer": answer})


if __name__ == "__main__":
 # app.run(debug=True)
  app.run(host="0.0.0.0", port=10000)