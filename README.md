# Phishing Link Checker

## Project Overview
Phishing Link Checker is a web-based application that checks URLs for suspicious characteristics using rule-based detection and a machine learning model.

## Features
- URL checking using FastAPI.
- Rule-based phishing detection.
- Machine learning prediction using Random Forest.
- URL feature extraction.
- Streamlit user interface.
- Admin Console for URL checking history.
- Chrome browser extension.

## Technologies Used
- Python
- FastAPI
- Streamlit
- Scikit-learn
- Joblib
- SQLite
- JavaScript
- Chrome Extension Manifest V3

## How to Run

### 1. Start FastAPI
python -m uvicorn App.api:app --reload

### 2. Start Streamlit
python -m streamlit run App/app.py

### 3. Open the application
http://localhost:8501

### 4. Open API documentation
http://127.0.0.1:8000/docs

## Project Structure
- App/api.py
- App/app.py
- App/database.py
- App/feature.py
- App/train_model.py
- App/test_feature.py
- App/data/sample_urls.csv
- App/browser_extension/
- main.py

## Note
This is an educational project. Its sample-trained model is not a substitute for professional phishing protection.