import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
import joblib

# Create dummy data
data = {
    'brand': ['Toyota', 'Honda', 'Ford', 'BMW', 'Audi', 'Toyota', 'Honda', 'Ford', 'BMW', 'Audi'] * 10,
    'year': [2010, 2012, 2015, 2018, 2020, 2011, 2013, 2016, 2019, 2021] * 10,
    'mileage': [120000, 100000, 80000, 40000, 20000, 110000, 90000, 70000, 30000, 10000] * 10,
    'price': [5000, 7000, 12000, 25000, 35000, 5500, 7500, 13000, 27000, 38000] * 10
}

df = pd.DataFrame(data)

# Features and Target
X = df[['brand', 'year', 'mileage']]
y = df['price']

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(handle_unknown='ignore'), ['brand'])
    ],
    remainder='passthrough'
)

# Model Pipeline
model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('regressor', LinearRegression())
])

# Train
model.fit(X, y)

# Save
joblib.dump(model, 'car_price_model.pkl')
print("Model trained and saved to car_price_model.pkl")
