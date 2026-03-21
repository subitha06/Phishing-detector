import joblib
from feature_extraction import extract_features

model = joblib.load("model.pkl")

url = input("Enter URL to scan: ")

features = extract_features(url)

prediction = model.predict([features])

if prediction[0] == 1:
    print("⚠ Phishing URL detected")
else:
    print("Safe URL")
    