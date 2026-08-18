import numpy as np
from backend.model_loader import load_model
from backend.utils import preprocess_image

def predict_image(image_file):
    model = load_model()
    img = preprocess_image(image_file)

    pred = model.predict(img)[0][0]  # assuming sigmoid output

    malignant_prob = float(pred)
    benign_prob = float(1 - pred)

    if malignant_prob < 0.4:
        risk = "Low Risk"
    elif malignant_prob < 0.7:
        risk = "Moderate Risk"
    else:
        risk = "High Risk"

    return {
        "malignant": round(malignant_prob * 100, 2),
        "benign": round(benign_prob * 100, 2),
        "risk": risk
    }
