import os
import pickle

from flask import Flask, render_template, request, jsonify
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

# Initialize Flask application
app = Flask(__name__)

# Project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Model file paths
MODEL_PATH = os.path.join(BASE_DIR, "models", "best_fake_news_cnn.keras")
TOKENIZER_PATH = os.path.join(BASE_DIR, "models", "tokenizer.pkl")

# Model settings
MAX_LEN = 500

# Load trained CNN model
model = load_model(MODEL_PATH)

# Load trained tokenizer
with open(TOKENIZER_PATH, "rb") as file:
    tokenizer = pickle.load(file)

print("CNN model loaded successfully!")
print("Tokenizer loaded successfully!")


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Fake News Prediction API
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        news_text = data.get("news", "").strip()

        if not news_text:
            return jsonify({
                "error": "Please enter a news article."
            }), 400

        # Convert news text into numerical sequences
        sequence = tokenizer.texts_to_sequences([news_text])

        # Tokenization diagnostics
        print("ARTICLE RECEIVED:", news_text[:300])
        print("TOTAL WORDS:", len(news_text.split()))
        print("TOKENIZED WORDS:", len(sequence[0]))
        print("UNKNOWN WORD TOKENS:", sequence[0].count(1))
        print("FIRST 30 TOKENS:", sequence[0][:30])

        # Apply padding
        padded_sequence = pad_sequences(
            sequence,
            maxlen=MAX_LEN,
            padding="post",
            truncating="post"
        )

        # Make prediction using CNN
        prediction = float(
            model.predict(padded_sequence, verbose=0)[0][0]
        )

        print("RAW CNN PROBABILITY:", prediction)

        # Dataset label mapping:
        # Label 0 = REAL NEWS
        # Label 1 = FAKE NEWS

        if prediction >= 0.5:
            result = "FAKE NEWS"
            confidence = prediction * 100
        else:
            result = "REAL NEWS"
            confidence = (1 - prediction) * 100

        # Return prediction result
        return jsonify({
            "prediction": result,
            "confidence": round(confidence, 2),
            "raw_probability": round(prediction, 4)
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# Run Flask application
if __name__ == "__main__":
    app.run(debug=True)