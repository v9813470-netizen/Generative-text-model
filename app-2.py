# backend/app.py
from flask import Flask, request, jsonify
from transformers import pipeline

app = Flask(__name__)

# Load a text generation model (GPT-2 for demo)
generator = pipeline("text-generation", model="gpt2")

@app.route("/generate", methods=["POST"])
def generate_text():
    data = request.get_json()
    prompt = data.get("prompt", "")
    if not prompt:
        return jsonify({"error": "No prompt provided"}), 400
    
    output = generator(prompt, max_length=100, num_return_sequences=1)
    return jsonify({"generated_text": output[0]['generated_text']})

if __name__ == "__main__":
    app.run(debug=True)