import json
import os
import numpy as np

# Load feature columns dynamically from JSON
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FEATURE_PATH = os.path.join(BASE_DIR, "..", "data", "feature_names.json")

with open(FEATURE_PATH, 'r') as f:
    FEATURE_COLUMNS = json.load(f)

def build_feature_vector(parsed_entities: dict) -> list:
    entity_defaults = {col: 0 for col in FEATURE_COLUMNS}

    for key, value in parsed_entities.items():
        if key in entity_defaults and value is not None:
            entity_defaults[key] = value

   
    return [entity_defaults[col] for col in FEATURE_COLUMNS]
