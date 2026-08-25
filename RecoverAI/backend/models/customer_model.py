from typing import List, Dict, Any, Optional
from backend.utils.database import execute_query, execute_one, execute_write

class CustomerModel:
    @staticmethod
    def get_all(page: int = 1, limit: int = 20, search: Optional[str] = None, risk_level: Optional[str] = None) -> List[Dict[str, Any]]:
        """Retrieves paginated customers with optional risk level and search filters."""
        query = "SELECT * FROM customers WHERE 1=1"
        params = []

        if risk_level:
            query += " AND risk_level = ?"
            params.append(risk_level)

        if search:
            query += " AND (customer_id LIKE ? OR name LIKE ? OR email LIKE ?)"
            term = f"%{search}%"
            params.extend([term, term, term])

        query += " ORDER BY created_at DESC LIMIT ? OFFSET ?"
        offset = (page - 1) * limit
        params.extend([limit, offset])

        return execute_query(query, tuple(params))

    @staticmethod
    def count_all(search: Optional[str] = None, risk_level: Optional[str] = None) -> int:
        """Counts total customers matching filters for pagination metadata."""
        query = "SELECT COUNT(*) as total FROM customers WHERE 1=1"
        params = []

        if risk_level:
            query += " AND risk_level = ?"
            params.append(risk_level)

        if search:
            query += " AND (customer_id LIKE ? OR name LIKE ? OR email LIKE ?)"
            term = f"%{search}%"
            params.extend([term, term, term])

        res = execute_one(query, tuple(params))
        return res["total"] if res else 0

    @staticmethod
    def get_by_id(customer_id: str) -> Optional[Dict[str, Any]]:
        """Retrieves a single customer by customer ID."""
        query = "SELECT * FROM customers WHERE customer_id = ?"
        return execute_one(query, (customer_id,))

    @staticmethod
    def get_transactions(customer_id: str, limit: int = 50) -> List[Dict[str, Any]]:
        """Retrieves recent transaction history for a specific customer."""
        query = """
            SELECT * FROM transactions
            WHERE customer_id = ?
            ORDER BY created_at DESC
            LIMIT ?
        """
        return execute_query(query, (customer_id, limit))

    @staticmethod
    def update_stats(customer_id: str, is_recovery: bool = False, amount: float = 0.0) -> bool:
        """Updates payment counts and total spent when a recovery or payment occurs."""
        if is_recovery:
            query = """
                UPDATE customers
                SET successful_payments = successful_payments + 1,
                    failed_payments = MAX(0, failed_payments - 1),
                    total_spent = total_spent + ?,
                    updated_at = CURRENT_TIMESTAMP
                WHERE customer_id = ?
            """
            rows = execute_write(query, (amount, customer_id))
        else:
            query = """
                UPDATE customers
                SET total_transactions = total_transactions + 1,
                    updated_at = CURRENT_TIMESTAMP
                WHERE customer_id = ?
            """
            rows = execute_write(query, (customer_id,))
        return rows > 0