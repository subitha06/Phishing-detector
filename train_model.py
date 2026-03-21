import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier
from feature_extraction import extract_features

# Load dataset
data = pd.read_csv("dataset.csv")

X = []
y = []

for index, row in data.iterrows():
    url = row["url"]
    label = row["label"]

    features = extract_features(url)

    X.append(features)
    y.append(label)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X, y)

# Save model
pickle.dump(model, open("model.pkl", "wb"))

print("Model trained and saved as model.pkl")