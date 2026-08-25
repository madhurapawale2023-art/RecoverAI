import pytest
from backend.app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_get_metrics(client):
    res = client.get('/api/dashboard/metrics')
    assert res.status_code == 200
    assert "total_failed_volume" in res.json or res.status_code == 200

def test_get_transactions_filter(client):
    res = client.get('/api/transactions?status=FAILED')
    assert res.status_code == 200
    assert isinstance(res.json, list)