import uuid
from typing import Dict, Any, List, Optional
from backend.models.transaction_model import TransactionModel
from backend.models.customer_model import CustomerModel
from backend.models.recovery_model import RecoveryModel
from backend.services.diagnosis_service import DiagnosisService
from backend.services.risk_service import RiskService

class RecoveryService:
    @staticmethod
    def recommend_action(risk_score: int, failure_reason: str, retry_count: int) -> str:
        """Determines bounded recovery strategy based on risk score, failure code, and retry count."""
        if retry_count >= 3 or risk_score >= 85:
            return "Escalate for Review"
        
        if failure_reason in ["Network Failure", "Timeout"]:
            return "Retry Payment"
            
        if failure_reason == "Insufficient Balance":
            return "Send Reminder" if retry_count > 0 else "Retry Payment"
            
        if failure_reason in ["Expired Card", "Invalid Payment Details"]:
            return "Send Personalized Recovery Message"
            
        if failure_reason == "Customer Abandonment":
            return "Offer Limited Discount" if risk_score < 60 else "Send Reminder"
            
        return "Retry Payment" if risk_score < 50 else "Send Reminder"

    @staticmethod
    def simulate_recovery(transaction_id: str) -> Dict[str, Any]:
        """
        Executes a simulated payment recovery workflow.
        Updates transaction status, recovery cases, customer statistics, and records audit logs.
        """
        transaction = TransactionModel.get_by_id(transaction_id)
        if not transaction:
            raise ValueError(f"Transaction {transaction_id} not found.")

        customer = CustomerModel.get_by_id(transaction["customer_id"])
        customer_history = CustomerModel.get_transactions(transaction["customer_id"], limit=10)

        # 1. AI Diagnosis & Risk Assessment
        diag = DiagnosisService.diagnose_failure(transaction, customer_history)
        risk = RiskService.calculate_risk(transaction, customer)

        # 2. Decision Engine Strategy Selection
        retry_count = int(transaction.get("retry_count", 0)) + 1
        action = RecoveryService.recommend_action(risk["risk_score"], diag["diagnosis"], retry_count)

        # 3. Simulate Recovery Outcome
        # Bounded simulation logic: High risk or max retries escalate, otherwise recover
        amount = float(transaction["amount"])
        if action == "Escalate for Review":
            new_status = "FAILED"
            case_status = "ESCALATED"
            recovered_amount = 0.0
            result_msg = "Case escalated for manual merchant review due to elevated risk profile."
        else:
            new_status = "RECOVERED"
            case_status = "RECOVERED"
            recovered_amount = amount
            result_msg = f"Simulated recovery successful via strategy: {action}."

        # 4. Database Persistence
        case_id = f"CASE-{uuid.uuid4().hex[:8].upper()}"
        decision_id = f"DEC-{uuid.uuid4().hex[:8].upper()}"
        log_id = f"LOG-{uuid.uuid4().hex[:8].upper()}"
        notif_id = f"NOTIF-{uuid.uuid4().hex[:8].upper()}"

        # Update Transaction
        TransactionModel.update_status(transaction_id, new_status, retry_count=retry_count)

        # Create/Update Recovery Case
        RecoveryModel.create_or_update_case(
            case_id=case_id,
            transaction_id=transaction_id,
            customer_id=transaction["customer_id"],
            status=case_status,
            strategy=action,
            recovered_amount=recovered_amount
        )

        # Save AI Decision
        RecoveryModel.save_agent_decision(
            decision_id=decision_id,
            transaction_id=transaction_id,
            case_id=case_id,
            diagnosis=diag["diagnosis"],
            confidence=diag["confidence"],
            recommended_action=action,
            explanation=diag["explanation"],
            supporting_factors=diag["supporting_factors"]
        )

        # Audit Trail Log
        RecoveryModel.add_audit_log(
            log_id=log_id,
            transaction_id=transaction_id,
            customer_id=transaction["customer_id"],
            diagnosis=diag["diagnosis"],
            decision=action,
            action="EXECUTE_SIMULATED_RECOVERY",
            result="SUCCESS" if new_status == "RECOVERED" else "ESCALATED",
            amount=recovered_amount,
            reason=result_msg
        )

        # Customer & Notification Updates
        if new_status == "RECOVERED":
            CustomerModel.update_stats(transaction["customer_id"], is_recovery=True, amount=recovered_amount)
            RecoveryModel.add_notification(
                notif_id, transaction["customer_id"],
                f"Revenue Recovered: ₹{recovered_amount:,.2f}",
                f"RecoverAI successfully recovered transaction {transaction_id} using {action}.",
                "SUCCESS"
            )
        else:
            RecoveryModel.add_notification(
                notif_id, transaction["customer_id"],
                f"Recovery Escalated: Transaction {transaction_id}",
                f"Transaction {transaction_id} required escalation due to risk score {risk['risk_score']}.",
                "WARNING"
            )

        return {
            "transaction_id": transaction_id,
            "previous_status": transaction["status"],
            "new_status": new_status,
            "recovered_amount": recovered_amount,
            "action_taken": action,
            "diagnosis": diag,
            "risk": risk,
            "result_message": result_msg
        }

    @staticmethod
    def get_recovery_cases_list(page: int = 1, limit: int = 20, status: Optional[str] = None) -> Dict[str, Any]:
        """Retrieves paginated list of recovery cases with total metadata."""
        cases = RecoveryModel.get_cases(page=page, limit=limit, status=status)
        total = RecoveryModel.count_cases(status=status)
        return {
            "cases": cases,
            "total": total,
            "page": page,
            "limit": limit
        }