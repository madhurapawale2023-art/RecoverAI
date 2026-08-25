# RecoverAI — Database Schema & Data Architecture

This document specifies the database structure, entity models, field definitions, indexes, and lifecycle state machines used in **RecoverAI** (`backend/app.py` / SQLite / SQLAlchemy).

---

## 🗄️ Entity-Relationship Overview (ER Diagram)

```text
┌───────────────────────────┐         ┌────────────────────────────────┐
│         CUSTOMERS         │         │          TRANSACTIONS          │
├───────────────────────────┤         ├────────────────────────────────┤
│ PK  customer_id (VARCHAR) │ 1    *  │ PK  transaction_id (VARCHAR)   │
│     name (VARCHAR)        │─────────│ FK  customer_id (VARCHAR)      │
│     email (VARCHAR)       │         │     amount (FLOAT)             │
│     phone (VARCHAR)       │         │     payment_method (VARCHAR)   │
│     total_transactions    │         │     failure_reason (VARCHAR)   │
│     failed_payments       │         │     status (ENUM/VARCHAR)      │
│     created_at (DATETIME) │         │     retry_count (INTEGER)      │
└───────────────────────────┘         │     risk_score (INTEGER)       │
                                      │     created_at (DATETIME)      │
                                      │     updated_at (DATETIME)      │
                                      └───────────────┬────────────────┘
                                                      │ 1
                                                      │
                                                      │ *
                                      ┌───────────────┴────────────────┐
                                      │        RECOVERY_LOGS           │
                                      ├────────────────────────────────┤
                                      │ PK  log_id (INTEGER)           │
                                      │ FK  transaction_id (VARCHAR)   │
                                      │     action_taken (VARCHAR)     │
                                      │     confidence_score (FLOAT)   │
                                      │     status (VARCHAR)           │
                                      │     executed_at (DATETIME)     │
                                      └────────────────────────────────┘