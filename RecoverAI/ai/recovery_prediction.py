import os
import pickle
import numpy as np
from typing import Dict, Any

class RecoveryPredictor:
    """Uses trained Machine Learning models to predict the probability of successful recovery for a failed transaction."""

    MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
    MODEL_PATH = os.path.join(MODEL_DIR, "recovery_model.pkl")

    def __init__(self):
        self.model = self._load_model()

    def _load_model(self):
        """Loads the pickled model file if exists, else returns None."""
        if os.path.exists(self.MODEL_PATH):
            try:
                with open(self.MODEL_PATH, "rb") as f:
                    return pickle.load(f)
            except Exception as e:
                print(f"[AI Engine Error] Failed to load ML model: {e}")
                return None
        return None

    def predict_recoverability(self, features: Dict[str, Any]) -> Dict[str, Any]:
        """
        Predicts whether a payment failure can be automatically recovered.

        Args:
            features (dict): Extracted transaction features

        Returns:
            dict: Recovery likelihood, confidence score, and recommended strategy flag
        """
        amount = float(features.get("amount", 0.0))
        retry_count = int(features.get("retry_count", 0))
        is_high_value = int(features.get("is_high_value", 0))
        is_card_payment = int(features.get("is_card_payment", 0))
        historical_failure_rate = float(features.get("historical_failure_rate", 0.0))

        # Model evaluation or fallback logic
        if self.model:
            input_vector = np.array([[amount, retry_count, is_high_value, is_card_payment, historical_failure_rate]])
            probabilities = self.model.predict_proba(input_vector)[0]
            recoverable_prob = float(probabilities[1]) if len(probabilities) > 1 else 0.5
        else:
            # Heuristic Rule Fallback if model pkl is missing
            base_score = 0.80
            if retry_count > 2:
                base_score -= 0.30
            if historical_failure_rate > 0.5:
                base_score -= 0.25
            recoverable_prob = max(0.10, min(0.95, base_score))

        is_recoverable = recoverable_prob >= 0.50
        
        # Categorize confidence band
        if recoverable_prob >= 0.75:
            confidence_level = "HIGH"
        elif recoverable_prob >= 0.45:
            confidence_level = "MEDIUM"
        else:
            confidence_level = "LOW"

        return {
            "is_recoverable": is_recoverable,
            "recovery_probability": round(recoverable_prob, 2),
            "confidence_level": confidence_level,
            "recommended_next_action": "AUTOMATED_RETRY_SCHEDULE" if is_recoverable else "MANUAL_CUSTOMER_OUTREACH"
        }