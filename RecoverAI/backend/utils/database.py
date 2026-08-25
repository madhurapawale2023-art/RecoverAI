import sqlite3
import os
from typing import List, Dict, Any, Optional
from backend.config import Config

def get_db_connection() -> sqlite3.Connection:
    """Creates and returns a connection to the SQLite database with Row factory enabled."""
    db_path = Config.DATABASE_PATH
    
    # Ensure directory exists if missing
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def init_db() -> None:
    """Initializes the database tables if they do not exist."""
    schema_sql = """
    CREATE TABLE IF NOT EXISTS transactions (
        transaction_id TEXT PRIMARY KEY,
        customer_id TEXT NOT NULL,
        amount REAL NOT NULL,
        payment_method TEXT NOT NULL,
        failure_reason TEXT NOT NULL,
        status TEXT DEFAULT 'FAILED',
        retry_count INTEGER DEFAULT 0,
        risk_score INTEGER DEFAULT 0,
        customer_phone TEXT,
        customer_email TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS customers (
        customer_id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        phone TEXT,
        total_transactions INTEGER DEFAULT 0,
        failed_payments INTEGER DEFAULT 0,
        risk_level TEXT DEFAULT 'LOW',
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS recovery_logs (
        log_id INTEGER PRIMARY KEY AUTOINCREMENT,
        transaction_id TEXT NOT NULL,
        action_taken TEXT NOT NULL,
        confidence_score REAL NOT NULL,
        status TEXT NOT NULL,
        executed_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (transaction_id) REFERENCES transactions (transaction_id)
    );
    """
    execute_script(schema_sql)
    print("[Database] SQLite Database & Schema initialized successfully.")

def close_db(e: Optional[BaseException] = None) -> None:
    """Closes database connection context wrapper for Flask teardown."""
    pass

def execute_query(query: str, params: tuple = ()) -> List[Dict[str, Any]]:
    """Executes a SELECT query and returns the results as a list of dictionaries."""
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(query, params)
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()

def execute_one(query: str, params: tuple = ()) -> Optional[Dict[str, Any]]:
    """Executes a SELECT query and returns a single record as a dictionary or None."""
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(query, params)
        row = cursor.fetchone()
        return dict(row) if row else None
    finally:
        conn.close()

def execute_write(query: str, params: tuple = ()) -> int:
    """Executes an INSERT, UPDATE, or DELETE query and returns affected rows count."""
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        return cursor.rowcount
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()

def execute_script(script_sql: str) -> None:
    """Executes a multi-statement SQL script (e.g., schema creation)."""
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.executescript(script_sql)
        conn.commit()
    finally:
        conn.close()