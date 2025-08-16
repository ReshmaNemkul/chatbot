import os
import joblib
import numpy as np
from app.core.config import DATA_DIR

# Load model using DATA_DIR
model_path = os.path.join(DATA_DIR, "random_forest_modelmain.pkl")
model = joblib.load(model_path)

# Hardcoded feature order
feature_order = [
    "bedrooms",
    "bathrooms",
    "area_aana",
    "floors",
    "neighborhood_encoded",
    "city_encoded",
    "face_encoded",
    "road_type_encoded"
]

def predict_price(feature_vector):
    input_array = np.array([feature_vector])
    log_price = model.predict(input_array)[0]
    return np.expm1(log_price)
