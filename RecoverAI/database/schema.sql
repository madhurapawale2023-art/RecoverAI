-- Disable foreign keys momentarily to allow clean drop/recreate
PRAGMA foreign_keys = OFF;

DROP TABLE IF EXISTS notifications;
DROP TABLE IF EXISTS audit_logs;
DROP TABLE IF EXISTS agent_decisions;
DROP TABLE IF EXISTS recovery_cases;
DROP TABLE IF EXISTS transactions;
DROP TABLE IF EXISTS customers;

PRAGMA foreign_keys = ON;

-- -----------------------------------------------------------------------------
-- 1. CUSTOMERS TABLE
-- Stores profile data, historical metrics, and current risk tier.
-- -----------------------------------------------------------------------------
CREATE TABLE customers (
    customer_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone TEXT NOT NULL,
    risk_level TEXT NOT NULL CHECK(risk_level IN ('LOW', 'MEDIUM', 'HIGH')),
    total_transactions INTEGER DEFAULT 0,
    successful_payments INTEGER DEFAULT 0,
    failed_payments INTEGER DEFAULT 0,
    total_spent REAL DEFAULT 0.0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- -----------------------------------------------------------------------------
-- 2. TRANSACTIONS TABLE
-- Captures simulated payment attempts, failure reasons, and AI risk scores.
-- -----------------------------------------------------------------------------
CREATE TABLE transactions (
    transaction_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,
    amount REAL NOT NULL,
    currency TEXT DEFAULT 'INR',
    payment_method TEXT NOT NULL CHECK(payment_method IN ('UPI', 'CREDIT_CARD', 'DEBIT_CARD', 'NET_BANKING', 'AUTO_DEBIT')),
    status TEXT NOT NULL CHECK(status IN ('SUCCESSFUL', 'FAILED', 'RECOVERED', 'PENDING')),
    failure_reason TEXT CHECK(failure_reason IN ('Insufficient Balance', 'Bank Decline', 'Network Failure', 'Timeout', 'Expired Card', 'Invalid Payment Details', 'Customer Abandonment', 'Subscription Failure', NULL)),
    risk_score INTEGER DEFAULT 0 CHECK(risk_score BETWEEN 0 AND 100),
    retry_count INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id) ON DELETE CASCADE
);

-- -----------------------------------------------------------------------------
-- 3. RECOVERY CASES TABLE
-- Tracks life cycle and outcome of recovery interventions for failed transactions.
-- -----------------------------------------------------------------------------
CREATE TABLE recovery_cases (
    case_id TEXT PRIMARY KEY,
    transaction_id TEXT NOT NULL UNIQUE,
    customer_id TEXT NOT NULL,
    status TEXT NOT NULL CHECK(status IN ('ACTIVE', 'RECOVERED', 'PENDING', 'FAILED', 'ESCALATED', 'STOPPED')),
    current_strategy TEXT CHECK(current_strategy IN ('Retry Payment', 'Send Reminder', 'Send Personalized Recovery Message', 'Offer Limited Discount', 'Escalate for Review', 'Stop Recovery', NULL)),
    recovered_amount REAL DEFAULT 0.0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (transaction_id) REFERENCES transactions(transaction_id) ON DELETE CASCADE,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id) ON DELETE CASCADE
);

-- -----------------------------------------------------------------------------
-- 4. AGENT DECISIONS TABLE
-- Stores AI diagnostic outputs, rule evaluations, confidence, and explainability payload.
-- -----------------------------------------------------------------------------
CREATE TABLE agent_decisions (
    decision_id TEXT PRIMARY KEY,
    transaction_id TEXT NOT NULL,
    case_id TEXT,
    diagnosis TEXT NOT NULL,
    confidence REAL NOT NULL CHECK(confidence BETWEEN 0.0 AND 1.0),
    recommended_action TEXT NOT NULL,
    explanation TEXT NOT NULL,
    supporting_factors TEXT NOT NULL, -- Stored as JSON string
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (transaction_id) REFERENCES transactions(transaction_id) ON DELETE CASCADE,
    FOREIGN KEY (case_id) REFERENCES recovery_cases(case_id) ON DELETE SET NULL
);

-- -----------------------------------------------------------------------------
-- 5. AUDIT LOGS TABLE
-- Complete immutable trail of system events, recovery actions, and agent evaluations.
-- -----------------------------------------------------------------------------
CREATE TABLE audit_logs (
    log_id TEXT PRIMARY KEY,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    transaction_id TEXT,
    customer_id TEXT,
    agent TEXT NOT NULL DEFAULT 'RecoverAI-Agent',
    diagnosis TEXT,
    decision TEXT NOT NULL,
    action TEXT NOT NULL,
    result TEXT NOT NULL,
    amount REAL DEFAULT 0.0,
    reason TEXT NOT NULL,
    FOREIGN KEY (transaction_id) REFERENCES transactions(transaction_id) ON DELETE SET NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id) ON DELETE SET NULL
);

-- -----------------------------------------------------------------------------
-- 6. NOTIFICATIONS TABLE
-- Real-time system notifications for merchant users.
-- -----------------------------------------------------------------------------
CREATE TABLE notifications (
    notification_id TEXT PRIMARY KEY,
    customer_id TEXT,
    title TEXT NOT NULL,
    message TEXT NOT NULL,
    type TEXT NOT NULL CHECK(type IN ('SUCCESS', 'WARNING', 'INFO', 'ALERT')),
    is_read INTEGER DEFAULT 0 CHECK(is_read IN (0, 1)),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id) ON DELETE CASCADE
);

-- -----------------------------------------------------------------------------
-- INDEXES FOR PERFORMANCE
-- -----------------------------------------------------------------------------
CREATE INDEX idx_transactions_customer ON transactions(customer_id);
CREATE INDEX idx_transactions_status ON transactions(status);
CREATE INDEX idx_recovery_cases_transaction ON recovery_cases(transaction_id);
CREATE INDEX idx_recovery_cases_status ON recovery_cases(status);
CREATE INDEX idx_agent_decisions_transaction ON agent_decisions(transaction_id);
CREATE INDEX idx_audit_logs_transaction ON audit_logs(transaction_id);
CREATE INDEX idx_notifications_customer ON notifications(customer_id);
CREATE INDEX idx_notifications_is_read ON notifications(is_read);