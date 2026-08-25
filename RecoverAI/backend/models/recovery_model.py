from typing import List, Dict, Any, Optional
import json
from backend.utils.database import execute_query, execute_one, execute_write

class RecoveryModel:
    @staticmethod
    def get_cases(page: int = 1, limit: int = 20, status: Optional[str] = None) -> List[Dict[str, Any]]:
        """Retrieves recovery cases with optional status filter."""
        query = """
            SELECT r.*, t.amount, t.failure_reason, t.risk_score, c.name as customer_name
            FROM recovery_cases r
            JOIN transactions t ON r.transaction_id = t.transaction_id
            JOIN customers c ON r.customer_id = c.customer_id
            WHERE 1=1
        """
        params = []
        if status:
            query += " AND r.status = ?"
            params.append(status)

        query += " ORDER BY r.updated_at DESC LIMIT ? OFFSET ?"
        offset = (page - 1) * limit
        params.extend([limit, offset])

        return execute_query(query, tuple(params))

    @staticmethod
    def count_cases(status: Optional[str] = None) -> int:
        """Counts total recovery cases matching filter."""
        query = "SELECT COUNT(*) as total FROM recovery_cases WHERE 1=1"
        params = []
        if status:
            query += " AND status = ?"
            params.append(status)
        res = execute_one(query, tuple(params))
        return res["total"] if res else 0

    @staticmethod
    def create_or_update_case(case_id: str, transaction_id: str, customer_id: str, status: str, strategy: str, recovered_amount: float = 0.0) -> bool:
        """Inserts or updates a recovery case record."""
        existing = execute_one("SELECT case_id FROM recovery_cases WHERE transaction_id = ?", (transaction_id,))
        if existing:
            query = """
                UPDATE recovery_cases
                SET status = ?, current_strategy = ?, recovered_amount = ?, updated_at = CURRENT_TIMESTAMP
                WHERE transaction_id = ?
            """
            rows = execute_write(query, (status, strategy, recovered_amount, transaction_id))
        else:
            query = """
                INSERT INTO recovery_cases (case_id, transaction_id, customer_id, status, current_strategy, recovered_amount)
                VALUES (?, ?, ?, ?, ?, ?)
            """
            rows = execute_write(query, (case_id, transaction_id, customer_id, status, strategy, recovered_amount))
        return rows > 0

    @staticmethod
    def save_agent_decision(decision_id: str, transaction_id: str, case_id: Optional[str], diagnosis: str, confidence: float, recommended_action: str, explanation: str, supporting_factors: list) -> bool:
        """Saves an AI agent decision record."""
        query = """
            INSERT INTO agent_decisions (decision_id, transaction_id, case_id, diagnosis, confidence, recommended_action, explanation, supporting_factors)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        factors_json = json.dumps(supporting_factors) if isinstance(supporting_factors, list) else str(supporting_factors)
        rows = execute_write(query, (decision_id, transaction_id, case_id, diagnosis, confidence, recommended_action, explanation, factors_json))
        return rows > 0

    @staticmethod
    def add_audit_log(log_id: str, transaction_id: str, customer_id: str, diagnosis: str, decision: str, action: str, result: str, amount: float, reason: str, agent: str = "RecoverAI-Agent") -> bool:
        """Adds an entry to the audit log."""
        query = """
            INSERT INTO audit_logs (log_id, transaction_id, customer_id, agent, diagnosis, decision, action, result, amount, reason)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        rows = execute_write(query, (log_id, transaction_id, customer_id, agent, diagnosis, decision, action, result, amount, reason))
        return rows > 0

    @staticmethod
    def get_audit_logs(limit: int = 50) -> List[Dict[str, Any]]:
        """Retrieves recent audit logs."""
        query = "SELECT * FROM audit_logs ORDER BY timestamp DESC LIMIT ?"
        return execute_query(query, (limit,))

    @staticmethod
    def add_notification(notification_id: str, customer_id: str, title: str, message: str, type_: str) -> bool:
        """Inserts a new merchant notification."""
        query = """
            INSERT INTO notifications (notification_id, customer_id, title, message, type)
            VALUES (?, ?, ?, ?, ?)
        """
        rows = execute_write(query, (notification_id, customer_id, title, message, type_))
        return rows > 0

    @staticmethod
    def get_notifications(limit: int = 20) -> List[Dict[str, Any]]:
        """Retrieves recent notifications."""
        query = "SELECT * FROM notifications ORDER BY created_at DESC LIMIT ?"
        return execute_query(query, (limit,))