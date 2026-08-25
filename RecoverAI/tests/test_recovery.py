import pytest
from ai.recovery_prediction import RecoveryPredictor

def test_recovery_confidence_levels():
    predictor = RecoveryPredictor()
    
    # Low risk -> High recovery chance
    low_risk_features = {"amount": 500, "retry_count": 0, "historical_failure_rate": 0.05}
    res_high = predictor.predict_recoverability(low_risk_features)
    assert res_high["confidence_level"] in ["HIGH", "MEDIUM"]

    # High retries -> Lower recovery chance
    high_retry_features = {"amount": 50000, "retry_count": 4, "historical_failure_rate": 0.9}
    res_low = predictor.predict_recoverability(high_retry_features)
    assert res_low["recovery_probability"] < res_high["recovery_probability"]