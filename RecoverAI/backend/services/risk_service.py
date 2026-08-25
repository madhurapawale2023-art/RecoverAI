from typing import Dict, Any, List

class RiskService:
    @staticmethod
    def calculate_risk(transaction: Dict[str, Any], customer: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculates payment risk score (0-100) and risk tier based on transaction 
        amount, retry attempts, customer risk profile, and historical failure rate.
        """
        amount = float(transaction.get("amount", 0.0))
        retry_count = int(transaction.get("retry_count", 0))
        failure_reason = transaction.get("failure_reason", "")
        
        c_total = int(customer.get("total_transactions", 0)) or 1
        c_failed = int(customer.get("failed_payments", 0))
        c_risk_level = customer.get("risk_level", "LOW")
        
        failure_rate = c_failed / c_total
        score = 15  # Base risk score

        contributing_factors = []

        # Factor 1: Transaction Amount
        if amount > 15000:
            score += 25
            contributing_factors.append(f"High transaction value (₹{amount:,.2f}) increases default risk.")
        elif amount > 5000:
            score += 15
            contributing_factors.append(f"Above-average transaction value (₹{amount:,.2f}).")

        # Factor 2: Customer Risk Profile
        if c_risk_level == "HIGH":
            score += 30
            contributing_factors.append("Customer profile flagged as HIGH risk historically.")
        elif c_risk_level == "MEDIUM":
            score += 15
            contributing_factors.append("Customer profile classified as MEDIUM risk.")

        # Factor 3: Historical Failure Rate
        if failure_rate > 0.4:
            score += 20
            contributing_factors.append(f"High historical payment failure rate ({int(failure_rate * 100)}%).")
        elif failure_rate > 0.2:
            score += 10
            contributing_factors.append(f"Moderate historical payment failure rate ({int(failure_rate * 100)}%).")

        # Factor 4: Retry Count
        if retry_count >= 3:
            score += 20
            contributing_factors.append(f"High retry attempts ({retry_count}) without resolution.")
        elif retry_count >= 1:
            score += 10
            contributing_factors.append(f"Previous retry attempt failed ({retry_count}).")

        # Factor 5: Failure Reason Severity
        if failure_reason in ["Bank Decline", "Expired Card"]:
            score += 10
            contributing_factors.append(f"Hard failure code: '{failure_reason}'.")

        # Cap score between 0 and 100
        final_score = max(0, min(100, score))

        if final_score <= 30:
            risk_level = "LOW"
        elif final_score <= 70:
            risk_level = "MEDIUM"
        else:
            risk_level = "HIGH"

        return {
            "risk_score": final_score,
            "risk_level": risk_level,
            "contributing_factors": contributing_factors
        }