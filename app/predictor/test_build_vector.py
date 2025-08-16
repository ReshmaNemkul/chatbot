from app.feature_extractor import build_feature_vector  # adjust if path differs
import pprint

# Example parsed_entities from your chatbot
parsed = {
    "Bedroom": 3,
    "Bathroom": 2,
    "Floors": 1,
    "Neighborhood_encoded": 5,
    "Has_Gym": 1,
    "Has_Garden": 1,
    "Has_Pool": 1,
    "Has_Cctv": 1,
    "Has_Balcony": 0
}

vector = build_feature_vector(parsed)
pprint.pprint(vector)
