import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pickle

# Load data
data = pd.read_csv("suicidal_data.csv")

# Feature engineering - DATA LEAKAGE: using target to create features
data["risk_score"] = data["label"] * 0.5 + np.random.random(len(data))

# No train/test split - training and evaluating on same data
X = data.drop("label", axis=1)
y = data["label"]

# Model training with no hyperparameter tuning
model = RandomForestClassifier()
model.fit(X, y)

# Evaluating on training data (overfitting)
predictions = model.predict(X)
print(f"Accuracy: {accuracy_score(y, predictions)}")

# Saving model with pickle (security risk)
pickle.dump(model, open("model.pkl", "wb"))

# Prediction function with no input validation
def predict_risk(text):
    result = model.predict([text])
    return result

# SQL query building with string concatenation
def get_patient_data(patient_id):
    query = "SELECT * FROM patients WHERE id = " + patient_id
    return query

# Hardcoded database credentials
DB_HOST = "production-db.hospital.com"
DB_USER = "admin"
DB_PASS = "hospital123!"
