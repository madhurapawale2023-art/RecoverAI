import re
from typing import Dict, Any, Tuple

class DataPreprocessor:
    """Utility class to clean, validate, and normalize transaction data for AI models."""

    @staticmethod
    def clean_phone_number(phone: str) -> str:
        """Sanitizes phone numbers into a standard international format."""
        if not phone:
            return ""
        digits = re.sub(r'\D', '', phone)
        if len(digits) == 10:
            return f"+91{digits}"
        elif len(digits) == 12 and digits.startswith("91"):
            return f"+{digits}"
        return phone

    @staticmethod
    def normalize_amount(amount: Any) -> float:
        """Converts raw amount value into a clean float format."""
        try:
            cleaned = float(amount)
            return max(0.0, round(cleaned, 2))
        except (ValueError, TypeError):
            return 0.0

    @classmethod
    def preprocess_transaction(cls, raw_tx: Dict[str, Any]) -> Tuple[Dict[str, Any], bool]:
        """
        Cleans and structures a raw transaction payload.
        Returns:
            processed_data (dict): Cleaned dictionary
            is_valid (bool): Validation status
        """
        transaction_id = str(raw_tx.get("transaction_id", "")).strip()
        customer_id = str(raw_tx.get("customer_id", "")).strip()
        amount = cls.normalize_amount(raw_tx.get("amount", 0.0))
        
        # Validation checks
        if not transaction_id or not customer_id or amount <= 0:
            return raw_tx, False

        cleaned_data = {
            "transaction_id": transaction_id,
            "customer_id": customer_id,
            "amount": amount,
            "payment_method": str(raw_tx.get("payment_method", "UNKNOWN")).upper(),
            "failure_reason": str(raw_tx.get("failure_reason", "UNKNOWN")).upper(),
            "customer_phone": cls.clean_phone_number(str(raw_tx.get("customer_phone", ""))),
            "customer_email": str(raw_tx.get("customer_email", "")).lower().strip(),
            "retry_count": int(raw_tx.get("retry_count", 0)),
            "risk_score": int(raw_tx.get("risk_score", 0))
        }

        return cleaned_data, True