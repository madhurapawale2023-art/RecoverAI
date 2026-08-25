import os
import pickle
import numpy as np
from typing import Dict, Any, Tuple
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

class ModelTrainer:
    """Trains and evaluates Machine Learning models for Payment Failure Recovery prediction."""

    MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
    MODEL_PATH = os.path.join(MODEL_DIR, "recovery_model.pkl")

    def __init__(self, n_estimators: int = 100, max_depth: int = 10):
        self.model = RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=42
        )

    def generate_synthetic_data(self, samples: int = 500) -> Tuple[np.ndarray, np.ndarray]:
        """
        Generates synthetic transaction feature data for initial training.
        Features: [amount, retry_count, is_high_value, is_card_payment, historical_failure_rate]
        Target: 1 (Recoverable), 0 (Unrecoverable)
        """
        np.random.seed(42)
        
        # Random feature values
        amounts = np.random.uniform(100, 20000, samples)
        retries = np.random.randint(0, 5, samples)
        is_high_val = (amounts >= 10000).astype(int)
        is_card = np.random.choice([0, 1], samples)
        fail_rates = np.random.uniform(0.0, 1.0, samples)

        X = np.column_stack((amounts, retries, is_high_val, is_card, fail_rates))

        # Rule-based logic to simulate realistic targets
        # Lower retries + lower historical failure rate = Higher chance of recovery
        y = np.where((retries < 3) & (fail_rates < 0.6), 1, 0)

        return X, y

    def train_and_save(self) -> Dict[str, Any]:
        """
        Trains the Machine Learning model on features and exports the saved binary pkl file.
        """
        print("[AI Engine] Preparing dataset for model training...")
        X, y = self.generate_synthetic_data(samples=1000)

        # Train-Test Split
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Train Model
        print("[AI Engine] Training Random Forest Classifier...")
        self.model.fit(X_train, y_train)

        # Evaluate
        predictions = self.model.predict(X_test)
        accuracy = float(accuracy_score(y_test, predictions))
        print(f"[AI Engine] Model Accuracy: {accuracy * 100:.2f}%")

        # Save Model to File
        with open(self.MODEL_PATH, "wb") as f:
            pickle.dump(self.model, f)
        
        print(f"[AI Engine] Model successfully saved to {self.MODEL_PATH}")

        return {
            "status": "SUCCESS",
            "accuracy": round(accuracy, 4),
            "model_path": self.MODEL_PATH,
            "samples_trained": len(X_train)
        }

if __name__ == "__main__":
    trainer = ModelTrainer()
    trainer.train_and_save()