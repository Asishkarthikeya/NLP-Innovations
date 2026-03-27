"""
Suicidal Risk Prediction Model v3.

A production-ready text classification pipeline using scikit-learn
for predicting suicidal risk levels from clinical text data.
"""

import os
import logging
from typing import Optional

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, classification_report
from sklearn.pipeline import Pipeline
import joblib

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Constants
MODEL_PATH = "models/risk_classifier.joblib"
TEST_SIZE = 0.2
RANDOM_STATE = 42


def load_data(filepath: str) -> pd.DataFrame:
    """Load and validate the dataset from a CSV file.

    Args:
        filepath: Path to the CSV file containing the dataset.

    Returns:
        A pandas DataFrame with the loaded data.

    Raises:
        FileNotFoundError: If the specified file does not exist.
        ValueError: If required columns are missing.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Dataset not found: {filepath}")

    data = pd.read_csv(filepath)

    required_columns = {"text", "label"}
    if not required_columns.issubset(data.columns):
        missing = required_columns - set(data.columns)
        raise ValueError(f"Missing required columns: {missing}")

    logger.info("Loaded %d samples from %s", len(data), filepath)
    return data


def build_pipeline(n_estimators: int = 100, max_depth: int = 10) -> Pipeline:
    """Build a text classification pipeline with TF-IDF and Random Forest.

    Args:
        n_estimators: Number of trees in the random forest.
        max_depth: Maximum depth of each tree.

    Returns:
        A scikit-learn Pipeline ready for fitting.
    """
    return Pipeline([
        ("tfidf", TfidfVectorizer(max_features=5000, stop_words="english")),
        ("classifier", RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=RANDOM_STATE,
            n_jobs=-1,
        )),
    ])


def train_model(data: pd.DataFrame) -> tuple[Pipeline, dict]:
    """Train the classification model with proper evaluation.

    Args:
        data: DataFrame with 'text' and 'label' columns.

    Returns:
        A tuple of (trained_pipeline, evaluation_metrics).
    """
    X_train, X_test, y_train, y_test = train_test_split(
        data["text"],
        data["label"],
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=data["label"],
    )

    logger.info("Training set: %d samples, Test set: %d samples", len(X_train), len(X_test))

    pipeline = build_pipeline()
    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred, output_dict=True)

    metrics = {"accuracy": accuracy, "report": report}
    logger.info("Model accuracy on test set: %.4f", accuracy)

    return pipeline, metrics


def save_model(pipeline: Pipeline, path: str = MODEL_PATH) -> None:
    """Save the trained model to disk using joblib.

    Args:
        pipeline: The trained scikit-learn pipeline.
        path: File path to save the model.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    joblib.dump(pipeline, path)
    logger.info("Model saved to %s", path)


def load_model(path: str = MODEL_PATH) -> Optional[Pipeline]:
    """Load a trained model from disk.

    Args:
        path: File path to the saved model.

    Returns:
        The loaded pipeline, or None if the file doesn't exist.
    """
    if not os.path.exists(path):
        logger.warning("Model file not found: %s", path)
        return None

    return joblib.load(path)


def predict_risk(text: str, pipeline: Optional[Pipeline] = None) -> str:
    """Predict the suicidal risk level for a given text.

    Args:
        text: Clinical text to analyze.
        pipeline: A trained pipeline. If None, loads from disk.

    Returns:
        The predicted risk label as a string.

    Raises:
        ValueError: If the input text is empty or not a string.
        RuntimeError: If no trained model is available.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Input text must be a non-empty string.")

    if pipeline is None:
        pipeline = load_model()
        if pipeline is None:
            raise RuntimeError("No trained model available. Train one first.")

    prediction = pipeline.predict([text])
    return str(prediction[0])


if __name__ == "__main__":
    data = load_data("suicidal_data.csv")
    pipeline, metrics = train_model(data)
    save_model(pipeline)
    logger.info("Training complete. Metrics: %s", metrics)
