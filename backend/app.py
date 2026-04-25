from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np

app = Flask(__name__)
CORS(app)

print("Starting Flask...")

# Load model safely
try:
    model = pickle.load(open("model.pkl", "rb"))
    print("Model loaded successfully")
except Exception as e:
    print("Model loading failed:", e)
    model = None

@app.route('/')
def home():
    return "Backend is working!"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        print("Received:", data)

        if model is None:
            return jsonify({"error": "Model not loaded"})

        features = np.array([[ 
            float(data.get('sleep_duration', 0)),
            float(data.get('stress_level', 0)),
            float(data.get('exercise', 0)),
            float(data.get('screen_time', 0))
        ]])

        prediction = model.predict(features)[0]

        return jsonify({"prediction": prediction})

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"error": str(e)})
        
if __name__ == '__main__':
    app.run(debug=True)