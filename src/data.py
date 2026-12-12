"""Load and clean the Cleveland heart disease data.

The data comes from the UCI Machine Learning Repository. The file has
no header row. The target column holds values 0 to 4. We turn it into
a yes or no label: 0 means no disease, any value above 0 means disease.
"""

from pathlib import Path

import pandas as pd

COLUMN_NAMES = [
    "age",
    "sex",
    "chest_pain_type",
    "resting_bp",
    "cholesterol",
    "fasting_blood_sugar",
    "resting_ecg",
    "max_heart_rate",
    "exercise_angina",
    "oldpeak",
    "slope",
    "major_vessels",
    "thal",
    "target",
]


def load_heart_data(data_path=None):
    """Load the Cleveland heart disease file and return features and label."""
    if data_path is None:
        root = Path(__file__).resolve().parents[1]
        data_path = root / "data" / "heart_cleveland.csv"
    frame = pd.read_csv(data_path, header=None, names=COLUMN_NAMES, na_values="?")
    for column in COLUMN_NAMES:
        frame[column] = pd.to_numeric(frame[column], errors="coerce")
    frame = frame.dropna(subset=["target"])
    frame["target"] = (frame["target"] > 0).astype(int)
    for column in COLUMN_NAMES:
        if frame[column].isna().any():
            frame[column] = frame[column].fillna(frame[column].median())
    features = frame.drop(columns=["target"])
    label = frame["target"]
    return features, label
