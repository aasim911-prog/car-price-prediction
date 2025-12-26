from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd
import os

app = Flask(__name__)

# Load model
model_path = 'car_price_model.pkl'
if os.path.exists(model_path):
    model = joblib.load(model_path)
else:
    model = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({'error': 'Model not loaded. Please run model.py first.'})
    
    try:
        data = request.json
        brand = data.get('brand')
        year = int(data.get('year'))
        mileage = float(data.get('mileage'))
        
        # Create DataFrame for prediction
        input_data = pd.DataFrame({
            'brand': [brand],
            'year': [year],
            'mileage': [mileage]
        })
        
        # Predict
        prediction = model.predict(input_data)[0]
        
        return jsonify({'price': round(prediction, 2)})
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True)
