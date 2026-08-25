import pytest
from ai.failure_diagnosis import FailureDiagnoser
from ai.risk_prediction import RiskPredictor
from ai.recovery_prediction import RecoveryPredictor

def test_recovery_agent_pipeline():
    sample_tx = {
        "transaction_id": "TXN_AGENT_01",
        "customer_id": "CUST_99",
        "amount": 5000.0,
        "payment_method": "UPI",
        "failure_reason": "NETWORK_TIMEOUT",
        "retry_count": 0,
        "historical_failure_rate": 0.1
    }

    # Step 1: Diagnose
    diagnosis = FailureDiagnoser.diagnose(sample_tx)
    assert diagnosis["recommended_strategy"] == "IMMEDIATE_AUTO_RETRY"

    # Step 2: Risk Assessment
    risk = RiskPredictor.calculate_risk_score(sample_tx)
    assert risk["risk_level"] in ["LOW", "MEDIUM", "HIGH"]

    # Step 3: Recoverability Prediction
    predictor = RecoveryPredictor()
    prediction = predictor.predict_recoverability(sample_tx)
    assert prediction["recovery_probability"] > 0.0