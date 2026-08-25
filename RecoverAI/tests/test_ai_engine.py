import pytest
from ai.data_preprocessing import DataPreprocessor
from ai.failure_diagnosis import FailureDiagnoser
from ai.feature_engineering import FeatureEngineer
from ai.risk_prediction import RiskPredictor
from ai.recovery_prediction import RecoveryPredictor

def test_data_preprocessing():
    raw_tx = {
        "transaction_id": "TXN_TEST_01",
        "customer_id": "CUST_01",
        "amount": "1500.50",
        "payment_method": "upi",
        "failure_reason": "insufficient_funds",
        "customer_phone": "9876543210"
    }
    cleaned_data, is_valid = DataPreprocessor.preprocess_transaction(raw_tx)
    
    assert is_valid is True
    assert cleaned_data["amount"] == 1500.50
    assert cleaned_data["customer_phone"] == "+919876543210"
    assert cleaned_data["payment_method"] == "UPI"

def test_failure_diagnosis():
    tx_data = {"failure_reason": "INSUFFICIENT_FUNDS"}
    result = FailureDiagnoser.diagnose(tx_data)
    
    assert result["confidence"] >= 0.90
    assert result["recommended_strategy"] == "SCHEDULE_RETRY_PAYDAY"

def test_feature_engineering():
    tx_data = {
        "transaction_id": "TXN_TEST_02",
        "amount": 25000,
        "retry_count": 2,
        "payment_method": "CREDIT_CARD"
    }
    features = FeatureEngineer.extract_features(tx_data)
    
    assert features["is_high_value"] == 1
    assert features["is_card_payment"] == 1

def test_risk_prediction():
    features = {
        "amount": 60000,
        "retry_count": 3,
        "historical_failure_rate": 0.6,
        "is_hard_failure": 0,
        "hour_of_day": 14
    }
    risk_result = RiskPredictor.calculate_risk_score(features)
    
    assert risk_result["risk_score"] >= 70
    assert risk_result["risk_level"] == "HIGH"

def test_recovery_prediction():
    features = {
        "amount": 2000,
        "retry_count": 0,
        "is_high_value": 0,
        "is_card_payment": 1,
        "historical_failure_rate": 0.1
    }
    predictor = RecoveryPredictor()
    result = predictor.predict_recoverability(features)
    
    assert "is_recoverable" in result
    assert "recovery_probability" in result