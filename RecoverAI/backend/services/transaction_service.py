from typing import Dict, Any, Optional
from backend.models.transaction_model import TransactionModel
from backend.models.customer_model import CustomerModel
from backend.utils.database import execute_query, execute_one

class TransactionService:
    @staticmethod
    def get_transactions_list(page: int = 1, limit: int = 20, status: Optional[str] = None, 
                              search: Optional[str] = None, failure_reason: Optional[str] = None) -> Dict[str, Any]:
        """Retrieves paginated list of transactions with calculated summary metrics."""
        transactions = TransactionModel.get_all(
            page=page, limit=limit, status=status, search=search, failure_reason=failure_reason
        )
        total_count = TransactionModel.count_all(
            status=status, search=search, failure_reason=failure_reason
        )
        
        return {
            "transactions": transactions,
            "total": total_count,
            "page": page,
            "limit": limit
        }

    @staticmethod
    def get_transaction_detail(transaction_id: str) -> Optional[Dict[str, Any]]:
        """Retrieves complete details for a single transaction including recent customer history."""
        transaction = TransactionModel.get_by_id(transaction_id)
        if not transaction:
            return None

        # Fetch recent customer transaction history for context
        history = CustomerModel.get_transactions(transaction["customer_id"], limit=5)
        
        # Fetch associated agent decision if available
        decision = execute_one(
            "SELECT * FROM agent_decisions WHERE transaction_id = ? ORDER BY created_at DESC LIMIT 1",
            (transaction_id,)
        )
        
        # Fetch associated audit logs
        audit_logs = execute_query(
            "SELECT * FROM audit_logs WHERE transaction_id = ? ORDER BY timestamp DESC",
            (transaction_id,)
        )

        return {
            "transaction": transaction,
            "customer_history": history,
            "agent_decision": decision,
            "audit_logs": audit_logs
        }