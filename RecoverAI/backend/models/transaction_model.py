from typing import List, Dict, Any, Optional
from backend.utils.database import execute_query, execute_one, execute_write

class TransactionModel:
    @staticmethod
    def get_all(page: int = 1, limit: int = 20, status: Optional[str] = None, 
                search: Optional[str] = None, failure_reason: Optional[str] = None) -> List[Dict[str, Any]]:
        """Retrieves paginated transactions with optional status, search, and failure filters."""
        query = """
            SELECT t.*, c.name as customer_name, c.email as customer_email
            FROM transactions t
            JOIN customers c ON t.customer_id = c.customer_id
            WHERE 1=1
        """
        params = []

        if status:
            query += " AND t.status = ?"
            params.append(status)

        if failure_reason:
            query += " AND t.failure_reason = ?"
            params.append(failure_reason)

        if search:
            query += " AND (t.transaction_id LIKE ? OR c.name LIKE ? OR c.email LIKE ?)"
            term = f"%{search}%"
            params.extend([term, term, term])

        query += " ORDER BY t.created_at DESC LIMIT ? OFFSET ?"
        offset = (page - 1) * limit
        params.extend([limit, offset])

        return execute_query(query, tuple(params))

    @staticmethod
    def count_all(status: Optional[str] = None, search: Optional[str] = None, failure_reason: Optional[str] = None) -> int:
        """Counts total transactions matching filters for pagination metadata."""
        query = """
            SELECT COUNT(*) as total
            FROM transactions t
            JOIN customers c ON t.customer_id = c.customer_id
            WHERE 1=1
        """
        params = []

        if status:
            query += " AND t.status = ?"
            params.append(status)

        if failure_reason:
            query += " AND t.failure_reason = ?"
            params.append(failure_reason)

        if search:
            query += " AND (t.transaction_id LIKE ? OR c.name LIKE ? OR c.email LIKE ?)"
            term = f"%{search}%"
            params.extend([term, term, term])

        res = execute_one(query, tuple(params))
        return res["total"] if res else 0

    @staticmethod
    def get_by_id(transaction_id: str) -> Optional[Dict[str, Any]]:
        """Retrieves a single transaction by ID with associated customer details."""
        query = """
            SELECT t.*, c.name as customer_name, c.email as customer_email, 
                   c.phone as customer_phone, c.risk_level as customer_risk_level,
                   c.total_transactions as customer_total_tx, c.successful_payments as customer_success_tx,
                   c.failed_payments as customer_failed_tx
            FROM transactions t
            JOIN customers c ON t.customer_id = c.customer_id
            WHERE t.transaction_id = ?
        """
        return execute_one(query, (transaction_id,))

    @staticmethod
    def update_status(transaction_id: str, status: str, retry_count: Optional[int] = None) -> bool:
        """Updates transaction status and optionally increments retry count."""
        if retry_count is not None:
            query = """
                UPDATE transactions
                SET status = ?, retry_count = ?, updated_at = CURRENT_TIMESTAMP
                WHERE transaction_id = ?
            """
            rows = execute_write(query, (status, retry_count, transaction_id))
        else:
            query = """
                UPDATE transactions
                SET status = ?, updated_at = CURRENT_TIMESTAMP
                WHERE transaction_id = ?
            """
            rows = execute_write(query, (status, transaction_id))
        return rows > 0