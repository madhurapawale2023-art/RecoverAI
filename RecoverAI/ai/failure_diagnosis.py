from typing import Dict, Any

class FailureDiagnoser:
    """AI Service to analyze failed transactions and determine root causes with confidence scores."""

    DIAGNOSTIC_RULES = {
        "INSUFFICIENT_FUNDS": {
            "diagnosis": "Soft Failure: Customer account balance is insufficient.",
            "base_confidence": 0.95,
            "recommendation": "SCHEDULE_RETRY_PAYDAY",
            "supporting_factors": [
                "Bank returned error code 51 (Insufficient Funds)",
                "Transaction amount exceeds average balance history"
            ]
        },
        "NETWORK_TIMEOUT": {
            "diagnosis": "Technical Failure: Gateway connection timed out.",
            "base_confidence": 0.88,
            "recommendation": "IMMEDIATE_AUTO_RETRY",
            "supporting_factors": [
                "HTTP 504 gateway timeout recorded",
                "Payment gateway latency spiked above threshold"
            ]
        },
        "BANK_SERVER_DOWN": {
            "diagnosis": "Technical Failure: Issuing bank server is temporarily unreachable.",
            "base_confidence": 0.92,
            "recommendation": "SMART_ROUTING_ALTERNATE_GATEWAY",
            "supporting_factors": [
                "High failure rate detected for issuing bank network",
                "NPCI/Gateway downtime alert active"
            ]
        },
        "AUTHENTICATION_FAILED": {
            "diagnosis": "Customer Action Required: 3D Secure / OTP verification failed or expired.",
            "base_confidence": 0.85,
            "recommendation": "SEND_WHATSAPP_PAYMENT_LINK",
            "supporting_factors": [
                "OTP timeout error code received",
                "Customer abandoned payment modal before authorization"
            ]
        },
        "EXPIRED_CARD": {
            "diagnosis": "Hard Failure: Payment instrument details are outdated.",
            "base_confidence": 0.99,
            "recommendation": "NOTIFY_CUSTOMER_UPDATE_CARD",
            "supporting_factors": [
                "Card expiry date is in the past",
                "Issuing bank rejected transaction setup"
            ]
        }
    }

    @classmethod
    def diagnose(cls, transaction_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Diagnoses the failure reason for a given transaction.
        
        Args:
            transaction_data (dict): Cleaned transaction details
            
        Returns:
            dict: Diagnostic results including explanation, confidence, and action recommendations
        """
        reason = str(transaction_data.get("failure_reason", "")).upper()
        
        if reason in cls.DIAGNOSTIC_RULES:
            rule = cls.DIAGNOSTIC_RULES[reason]
            return {
                "diagnosis": rule["diagnosis"],
                "confidence": rule["base_confidence"],
                "explanation": f"Transaction failed due to {reason.replace('_', ' ').title()}.",
                "supporting_factors": rule["supporting_factors"],
                "recommended_strategy": rule["recommendation"]
            }
        
        # Generic fallback for unknown failure codes
        return {
            "diagnosis": "Unclassified Failure: Undefined payment gateway response.",
            "confidence": 0.60,
            "explanation": f"Unknown response received from payment provider: '{reason}'.",
            "supporting_factors": ["Non-standard failure code returned by processor"],
            "recommended_strategy": "MANUAL_REVIEW"
        }