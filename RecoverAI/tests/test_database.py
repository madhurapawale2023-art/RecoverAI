import pytest
from backend.app import app, db, Transaction

@pytest.fixture
def test_db():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.app_context():
        db.create_all()
        yield db
        db.drop_all()

def test_create_transaction_record(test_db):
    tx = Transaction(
        transaction_id="TXN_DB_100",
        customer_id="CUST_100",
        amount=1200.0,
        status="FAILED",
        failure_reason="INSUFFICIENT_FUNDS"
    )
    test_db.session.add(tx)
    test_db.session.commit()

    saved_tx = Transaction.query.filter_by(transaction_id="TXN_DB_100").first()
    assert saved_tx is not None
    assert saved_tx.amount == 1200.0