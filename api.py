from pathlib import Path
from urllib.parse import urlparse

import joblib
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from main import check_url
from App.database import init_db, get_history
from App.feature import extract_features


app = FastAPI(title="Phishing Link Checker API")


# Load trained ML model
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "phishing_model.joblib"

model = None

if MODEL_PATH.exists():
    model = joblib.load(MODEL_PATH)
    print("ML model loaded successfully!")
else:
    print("ML model file not found!")


# URL request model
class URLRequest(BaseModel):
    url: str = Field(min_length=1, max_length=2048)


# Initialize database
@app.on_event("startup")
def startup():
    init_db()


# Home route
@app.get("/")
def home():
    return {
        "message": "Phishing Link Checker API is running!"
    }


# Validate URL
def validate_url(url: str):
    url = url.strip()

    if not url:
        raise HTTPException(
            status_code=400,
            detail="URL cannot be empty."
        )

    parsed_url = urlparse(url)

    if parsed_url.scheme not in ("http", "https"):
        raise HTTPException(
            status_code=400,
            detail="URL must start with http:// or https://"
        )

    if not parsed_url.hostname:
        raise HTTPException(
            status_code=400,
            detail="Please enter a valid URL with a hostname."
        )

    return url


# Check URL
@app.post("/check")
def check_link(request: URLRequest):

    url = validate_url(request.url)

    try:
        # Existing rule-based detection
        result = check_url(url)

        # Machine learning prediction
        if model is not None:
            features = extract_features(url)
            feature_values = list(features.values())

            prediction = int(
                model.predict([feature_values])[0]
            )

            result["ml_prediction"] = (
                "Suspicious" if prediction == 1
                else "Likely Safe"
            )

        else:
            result["ml_prediction"] = "Unavailable"

        return result

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"URL checking failed: {str(e)}"
        )


# View URL checking history
@app.get("/history")
def history():
    try:
        return get_history()

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Could not retrieve URL history: {str(e)}"
        )