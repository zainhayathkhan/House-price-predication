from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import os

app = Flask(__name__)
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'house_model.pkl')
model = None

# Try to load a serialized model if present. If not, we fall back to a simple heuristic.
try:
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
        app.logger.info('Loaded house_model.pkl')
    else:
        app.logger.info('No house_model.pkl found — using fallback heuristic')
except Exception as e:
    app.logger.warning('Failed to load model, using fallback. Error: %s', e)
    model = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    # Accept both JSON (async) and form-encoded submissions (fallback)
    try:
        if request.is_json:
            payload = request.get_json()
            area = float(payload.get('area', 0))
            beds = float(payload.get('beds', 0))
            baths = float(payload.get('baths', 0))
            age = float(payload.get('age', 0))
        else:
            area = float(request.form.get('area', 0))
            beds = float(request.form.get('beds', 0))
            baths = float(request.form.get('baths', 0))
            age = float(request.form.get('age', 0))
    except Exception as e:
        return jsonify({'error': 'Invalid input: {}'.format(e)}), 400

    # Prepare features for the model: 2D array
    features = np.array([[area, beds, baths, age]])

    # If a model is available, use it. Otherwise use a fallback linear formula.
    if model is not None:
        try:
            pred = model.predict(features)[0]
            pred = float(pred)
        except Exception as e:
            app.logger.warning('Model prediction failed, falling back. Error: %s', e)
            pred = 50000 + (area * 120) + (beds * 25000) + (baths * 15000) - (age * 1200)
    else:
        pred = 50000 + (area * 120) + (beds * 25000) + (baths * 15000) - (age * 1200)

    return jsonify({'prediction': float(pred)})

if __name__ == '__main__':
    # For local development only. Production should use gunicorn or similar.
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=True)
