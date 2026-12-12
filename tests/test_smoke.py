"""Smoke tests for the heart disease pipeline."""

import unittest

from src.data import load_heart_data


class TestHeartData(unittest.TestCase):
    def test_load_shape_and_labels(self):
        features, label = load_heart_data()
        self.assertEqual(len(features), 303)
        self.assertEqual(len(label), 303)
        self.assertEqual(features.shape[1], 13)
        self.assertFalse(features.isna().any().any())
        self.assertEqual(sorted(label.unique().tolist()), [0, 1])

    def test_small_training_run(self):
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.metrics import accuracy_score
        from sklearn.model_selection import train_test_split

        features, label = load_heart_data()
        x_train, x_test, y_train, y_test = train_test_split(
            features, label, test_size=0.2, random_state=42, stratify=label
        )
        model = RandomForestClassifier(n_estimators=10, random_state=42)
        model.fit(x_train, y_train)
        score = accuracy_score(y_test, model.predict(x_test))
        self.assertTrue(0.0 <= score <= 1.0)


if __name__ == "__main__":
    unittest.main()
