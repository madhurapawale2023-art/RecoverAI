from datetime import datetime
from typing import Dict, Any, List

class FeatureEngineer:
    """Extracts machine learning and rule-engine features from transaction and customer metrics."""

    HIGH_RISK_FAILURE_REASONS = ["EXPIRED_CARD", "SUSPECTED_FRAUD", "RESTRICTED_CARD"]
    CARD_PAYMENT_METHODS = ["CREDIT_CARD", "DEBIT_CARD"]

    @classmethod
    def extract_features(cls, transaction: Dict[str, Any], customer_history: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Transforms raw transaction and customer profile into ML-ready numerical and categorical features.

        Args:
            transaction (dict): Cleaned transaction data
            customer_history (dict, optional): Aggregated historical customer stats

        Returns:
            dict: Structured feature set
        """
        amount = float(transaction.get("amount", 0.0))
        retry_count = int(transaction.get("retry_count", 0))
        payment_method = str(transaction.get("payment_method", "UNKNOWN")).upper()
        failure_reason = str(transaction.get("failure_reason", "UNKNOWN")).upper()

        # Parse timestamp features
        created_at_str = transaction.get("created_at")
        if created_at_str:
            try:
                created_at = datetime.fromisoformat(created_at_str.replace("Z", "+00:00"))
                hour_of_day = created_at.hour
                is_weekend = 1 if created_at.weekday() >= 5 else 0
            except ValueError:
                hour_of_day = 12
                is_weekend = 0
        else:
            hour_of_day = 12
            is_weekend = 0

        # Customer historical features
        if customer_history:
            total_tx = max(1, int(customer_history.get("total_transactions", 1)))
            failed_tx = int(customer_history.get("failed_payments", 0))
            historical_failure_rate = round(failed_tx / total_tx, 2)
            past_risk_level = customer_history.get("risk_level", "LOW")
        else:
            historical_failure_rate = 0.0
            past_risk_level = "UNKNOWN"

        # Derived Domain Flags
        is_high_value = 1 if amount >= 10000 else 0
        is_card_payment = 1 if payment_method in cls.CARD_PAYMENT_METHODS else 0
        is_hard_failure = 1 if failure_reason in cls.HIGH_RISK_FAILURE_REASONS else 0

        features = {
            "transaction_id": transaction.get("transaction_id"),
            "customer_id": transaction.get("customer_id"),
            "amount": amount,
            "is_high_value": is_high_value,
            "retry_count": retry_count,
            "hour_of_day": hour_of_day,
            "is_weekend": is_weekend,
            "is_card_payment": is_card_payment,
            "is_hard_failure": is_hard_failure,
            "historical_failure_rate": historical_failure_rate,
            "past_risk_level": past_risk_level,
            "payment_method_code": payment_method
        }

        return features

    @classmethod
    def batch_extract_features(cls, transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Processes a batch list of raw transactions into feature representations."""
        return [cls.extract_features(tx) for tx in transactions]