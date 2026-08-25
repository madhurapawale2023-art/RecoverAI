import os
import sqlite3
import random
from datetime import datetime, timedelta
import json

# Absolute Database Path configuration
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "recoverai.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "database", "schema.sql")

FIRST_NAMES = ["Aarav", "Ananya", "Rohan", "Priya", "Vikram", "Isha", "Rahul", "Neha", "Aditya", "Pooja", 
               "Siddharth", "Kavya", "Amit", "Sneha", "Karan", "Tanvi", "Dev", "Meera", "Arjun", "Riya"]
LAST_NAMES = ["Sharma", "Verma", "Patel", "Mehta", "Rao", "Nair", "Iyer", "Gupta", "Joshi", "Singhania", 
              "Deshmukh", "Chatterjee", "Reddy", "Kulkarni", "Chawla", "Bhasin", "Malhotra", "Kapoor"]

PAYMENT_METHODS = ["UPI", "CREDIT_CARD", "DEBIT_CARD", "NET_BANKING", "AUTO_DEBIT"]
FAILURE_REASONS = [
    "Insufficient Balance",
    "Bank Decline",
    "Network Failure",
    "Timeout",
    "Expired Card",
    "Invalid Payment Details",
    "Customer Abandonment",
    "Subscription Failure"
]

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    with open(SCHEMA_PATH, "r") as f:
        schema_sql = f.read()
    
    cursor.executescript(schema_sql)
    conn.commit()
    conn.close()
    print("Database schema initialized successfully.")

def seed_data():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    random.seed(42)  # Deterministic seed for repeatable synthetic data
    now = datetime.now()

    print("Seeding 200 Synthetic Customers...")
    customers = []
    for i in range(1, 201):
        c_id = f"CUST-{i:04d}"
        fname = random.choice(FIRST_NAMES)
        lname = random.choice(LAST_NAMES)
        name = f"{fname} {lname}"
        email = f"{fname.lower()}.{lname.lower()}{i}@example.com"
        phone = f"+91 9{random.randint(100000009, 999999999)}"
        risk_level = random.choice(["LOW", "LOW", "LOW", "MEDIUM", "HIGH"])
        customers.append((c_id, name, email, phone, risk_level, 0, 0, 0, 0.0, (now - timedelta(days=random.randint(30, 365))).isoformat()))

    cursor.executemany("""
        INSERT INTO customers (customer_id, name, email, phone, risk_level, total_transactions, successful_payments, failed_payments, total_spent, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, customers)

    print("Seeding 1,000 Synthetic Transactions...")
    transactions = []
    recovery_cases = []
    agent_decisions = []
    audit_logs = []
    notifications = []

    case_counter = 1
    decision_counter = 1
    log_counter = 1
    notif_counter = 1

    customer_stats = {c[0]: {"total": 0, "success": 0, "failed": 0, "spent": 0.0} for c in customers}

    for i in range(1, 1001):
        t_id = f"TXN-{i:06d}"
        c_id = f"CUST-{random.randint(1, 200):04d}"
        amount = round(random.choice([499, 999, 1499, 2999, 4999, 8999, 12999, 19999, 24999]), 2)
        payment_method = random.choice(PAYMENT_METHODS)
        created_at = now - timedelta(days=random.randint(0, 30), hours=random.randint(0, 23), minutes=random.randint(0, 59))
        
        # 70% Success, 30% Failed/Recovered
        rand_val = random.random()
        if rand_val < 0.68:
            status = "SUCCESSFUL"
            failure_reason = None
            risk_score = random.randint(5, 25)
            retry_count = 0
            customer_stats[c_id]["success"] += 1
            customer_stats[c_id]["spent"] += amount
        elif rand_val < 0.88:
            status = "RECOVERED"
            failure_reason = random.choice(FAILURE_REASONS)
            risk_score = random.randint(20, 65)
            retry_count = random.randint(1, 2)
            customer_stats[c_id]["success"] += 1
            customer_stats[c_id]["spent"] += amount
        else:
            status = "FAILED"
            failure_reason = random.choice(FAILURE_REASONS)
            risk_score = random.randint(60, 95)
            retry_count = random.randint(1, 3)
            customer_stats[c_id]["failed"] += 1

        customer_stats[c_id]["total"] += 1

        transactions.append((
            t_id, c_id, amount, 'INR', payment_method, status, failure_reason, risk_score, retry_count, created_at.isoformat(), created_at.isoformat()
        ))

        # Create associated recovery entries for FAILED or RECOVERED
        if status in ["FAILED", "RECOVERED"]:
            case_id = f"CASE-{case_counter:05d}"
            case_counter += 1

            if status == "RECOVERED":
                case_status = "RECOVERED"
                strategy = random.choice(["Retry Payment", "Send Reminder", "Offer Limited Discount"])
                recovered_amt = amount
            else:
                case_status = random.choice(["ACTIVE", "PENDING", "FAILED", "ESCALATED"])
                strategy = random.choice(["Retry Payment", "Send Reminder", "Send Personalized Recovery Message", "Escalate for Review"])
                recovered_amt = 0.0

            recovery_cases.append((
                case_id, t_id, c_id, case_status, strategy, recovered_amt, created_at.isoformat(), created_at.isoformat()
            ))

            # Agent Decision
            decision_id = f"DEC-{decision_counter:05d}"
            decision_counter += 1
            confidence = round(random.uniform(0.78, 0.98), 2)
            explanation = f"Synthetic Demo AI diagnosed {failure_reason} for transaction {t_id}. Recommended strategy: {strategy}."
            factors = json.dumps([
                f"Failure reason identified: {failure_reason}",
                f"Customer calculated risk score: {risk_score}/100",
                f"Transaction amount: INR {amount}"
            ])

            agent_decisions.append((
                decision_id, t_id, case_id, failure_reason, confidence, strategy, explanation, factors, created_at.isoformat()
            ))

            # Audit Log
            log_id = f"LOG-{log_counter:06d}"
            log_counter += 1
            audit_logs.append((
                log_id, created_at.isoformat(), t_id, c_id, "RecoverAI-Agent", failure_reason, strategy,
                "EXECUTE_SIMULATION" if status == "RECOVERED" else "EVALUATE_RECOVERY",
                "SUCCESS" if status == "RECOVERED" else "IN_PROGRESS",
                recovered_amt, f"Automated response executed for {failure_reason}."
            ))

            # Notification for failures/recoveries
            notif_id = f"NOTIF-{notif_counter:06d}"
            notif_counter += 1
            if status == "RECOVERED":
                notif_title = f"Revenue Recovered: ₹{amount:,.2f}"
                notif_msg = f"RecoverAI agent successfully recovered transaction {t_id} via {strategy}."
                notif_type = "SUCCESS"
            else:
                notif_title = f"Payment Failed: ₹{amount:,.2f}"
                notif_msg = f"Transaction {t_id} failed due to {failure_reason}. Recovery case {case_id} initialized."
                notif_type = "WARNING" if risk_score < 70 else "ALERT"

            notifications.append((
                notif_id, c_id, notif_title, notif_msg, notif_type, random.choice([0, 1]), created_at.isoformat()
            ))

    cursor.executemany("""
        INSERT INTO transactions (transaction_id, customer_id, amount, currency, payment_method, status, failure_reason, risk_score, retry_count, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, transactions)

    cursor.executemany("""
        INSERT INTO recovery_cases (case_id, transaction_id, customer_id, status, current_strategy, recovered_amount, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, recovery_cases)

    cursor.executemany("""
        INSERT INTO agent_decisions (decision_id, transaction_id, case_id, diagnosis, confidence, recommended_action, explanation, supporting_factors, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, agent_decisions)

    cursor.executemany("""
        INSERT INTO audit_logs (log_id, timestamp, transaction_id, customer_id, agent, diagnosis, decision, action, result, amount, reason)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, audit_logs)

    cursor.executemany("""
        INSERT INTO notifications (notification_id, customer_id, title, message, type, is_read, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, notifications)

    # Update Customer aggregated metrics
    for c_id, stats in customer_stats.items():
        cursor.execute("""
            UPDATE customers 
            SET total_transactions = ?, successful_payments = ?, failed_payments = ?, total_spent = ?
            WHERE customer_id = ?
        """, (stats["total"], stats["success"], stats["failed"], stats["spent"], c_id))

    conn.commit()
    conn.close()
    print("Database successfully seeded with synthetic demo data!")

if __name__ == "__main__":
    init_db()
    seed_data()