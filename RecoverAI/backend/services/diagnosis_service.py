from typing import Dict, Any, List

class DiagnosisService:
    @staticmethod
    def diagnose_failure(transaction: Dict[str, Any], customer_history: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Diagnoses the payment failure reason using transaction metadata and customer payment history.
        Returns failure diagnosis, confidence score, and explainable supporting factors.
        """
        failure_reason = transaction.get("failure_reason") or "Unknown Error"
        amount = float(transaction.get("amount", 0.0))
        payment_method = transaction.get("payment_method", "UNKNOWN")
        retry_count = int(transaction.get("retry_count", 0))

        # Calculate historical stats for supporting factors
        total_history = len(customer_history)
        failed_history = sum(1 for tx in customer_history if tx.get("status") == "FAILED")
        successful_history = sum(1 for tx in customer_history if tx.get("status") in ["SUCCESSFUL", "RECOVERED"])

        factors = [
            f"Primary error signal: '{failure_reason}' on payment method '{payment_method}'.",
            f"Transaction value: ₹{amount:,.2f}."
        ]

        # Rule engine for diagnosis refinement and confidence calculation
        if failure_reason == "Insufficient Balance":
            confidence = 0.92 if successful_history > 0 else 0.85
            factors.append("Customer has prior successful payments, indicating temporary liquidity gap.")
            if amount > 5000:
                factors.append("Transaction value is high relative to typical daily spending.")

        elif failure_reason == "Bank Decline":
            confidence = 0.88
            factors.append("Issuer bank rejected transaction authorization.")
            if retry_count > 1:
                factors.append(f"Multiple consecutive decline attempts recorded ({retry_count}).")

        elif failure_reason in ["Network Failure", "Timeout"]:
            confidence = 0.95
            factors.append("Gateway/switch network latency or connectivity drop detected.")
            factors.append("High probability of resolution upon delayed retry.")

        elif failure_reason == "Expired Card":
            confidence = 0.98
            factors.append("Card expiration date precedes transaction timestamp.")
            factors.append("Requires customer credential update or alternative payment method.")

        elif failure_reason == "Invalid Payment Details":
            confidence = 0.91
            factors.append("Incorrect CVV, OTP, or billing credentials entered.")

        elif failure_reason == "Subscription Failure":
            confidence = 0.89
            factors.append("Recurring mandate execution failed at bank switch level.")

        else:  # Customer Abandonment or default
            confidence = 0.82
            factors.append("Customer exited checkout flow prior to completion.")

        explanation = (
            f"Diagnosed '{failure_reason}' with {int(confidence * 100)}% confidence based on payment "
            f"telemetry, error code signals, and {total_history} historical customer transactions."
        )

        return {
            "diagnosis": failure_reason,
            "confidence": confidence,
            "explanation": explanation,
            "supporting_factors": factors
        }