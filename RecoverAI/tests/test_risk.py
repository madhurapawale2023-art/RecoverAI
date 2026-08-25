import pytest
from ai.risk_prediction import RiskPredictor

def test_risk_score_calculation():
    high_risk = RiskPredictor.calculate_risk_score({
        "amount": 75000,
        "retry_count": 4,
        "historical_failure_rate": 0.7,
        "is_hard_failure": 1,
        "hour_of_day": 2
    })
    assert high_risk["risk_score"] >= 70
    assert high_risk["risk_level"] == "HIGH"

    low_risk = RiskPredictor.calculate_risk_score({
        "amount": 500,
        "retry_count": 0,
        "historical_failure_rate": 0.0,
        "is_hard_failure": 0,
        "hour_of_day": 14
    })
    assert low_risk["risk_score"] < 40
    assert low_risk["risk_level"] == "LOW"