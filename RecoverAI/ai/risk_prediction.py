from typing import Dict, Any, List

class RiskPredictor:
    """Evaluates financial and behavioral factors to calculate transaction risk scores."""

    @classmethod
    def calculate_risk_score(cls, features: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculates a dynamic risk score between 0 and 100 based on transaction features.

        Args:
            features (dict): Extracted transaction and customer features

        Returns:
            dict: Risk score, risk category level, and contributing factors
        """
        score = 20  # Baseline risk score
        contributing_factors: List[str] = []

        amount = float(features.get("amount", 0.0))
        retry_count = int(features.get("retry_count", 0))
        historical_failure_rate = float(features.get("historical_failure_rate", 0.0))
        is_hard_failure = int(features.get("is_hard_failure", 0))
        is_weekend = int(features.get("is_weekend", 0))
        hour_of_day = int(features.get("hour_of_day", 12))

        # Risk Factor 1: High Transaction Amount
        if amount >= 50000:
            score += 25
            contributing_factors.append("High-value transaction threshold exceeded (>= ₹50,000)")
        elif amount >= 15000:
            score += 15
            contributing_factors.append("Medium-high value transaction (>= ₹15,000)")

        # Risk Factor 2: Excessive Retries
        if retry_count >= 3:
            score += 30
            contributing_factors.append("Multiple failed retry attempts detected")
        elif retry_count == 2:
            score += 15
            contributing_factors.append("Repeated payment attempt")

        # Risk Factor 3: Historical Failure Behavior
        if historical_failure_rate >= 0.50:
            score += 25
            contributing_factors.append("Customer history shows >50% payment failure rate")

        # Risk Factor 4: Hard Failure Reasons
        if is_hard_failure == 1:
            score += 20
            contributing_factors.append("Non-recoverable failure code reported by payment gateway")

        # Risk Factor 5: Off-Hour Anomalies (11 PM - 4 AM)
        if hour_of_day >= 23 or hour_of_day <= 4:
            score += 10
            contributing_factors.append("Transaction initiated during high-risk late night hours")

        # Cap score between 0 and 100
        final_score = min(100, max(0, score))

        # Assign Risk Category
        if final_score >= 70:
            risk_level = "HIGH"
        elif final_score >= 40:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"

        return {
            "risk_score": final_score,
            "risk_level": risk_level,
            "contributing_factors": contributing_factors if contributing_factors else ["Normal transaction pattern"]
        }