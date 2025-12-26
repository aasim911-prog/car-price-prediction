# AI Car Price Predictor

An intelligent car price prediction application powered by Machine Learning.

## Features
- **Accurate Predictions**: Uses a dataset-trained Linear Regression model.
- **Modern UI**: Glassmorphism design with smooth animations.
- **REST API**: Flask backend serving predictions.

## Setup
1. **Clone the repository**
   ```bash
   git clone https://github.com/aasim911-prog/car-price-prediction.git
   cd car-price-prediction
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Train the Model** (Generates `car_price_model.pkl`)
   ```bash
   python model.py
   ```

4. **Run the Application**
   ```bash
   python app.py
   ```
   Visit `http://127.0.0.1:5000` in your browser.

## Technologies
- **Backend**: Flask, Scikit-learn, Pandas
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)

## License
MIT
