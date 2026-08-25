import uuid
import random
from typing import Dict, Any, List, Optional
from backend.models.transaction_model import TransactionModel
from backend.models.customer_model import CustomerModel
from backend.utils.database import execute_query
from backend.services.diagnosis_service import DiagnosisService
from backend.services.risk_service import RiskService
from backend.services.recovery_service import RecoveryService

class AgentService:
    @staticmethod
    def analyze_transaction(transaction_id: str) -> Dict[str, Any]:
        """
        Runs complete AI diagnostic evaluation on a payment failure without executing simulated recovery.
        Returns failure diagnosis, confidence score, risk assessment, and recommended strategy.
        """
        transaction = TransactionModel.get_by_id(transaction_id)
        if not transaction:
            raise ValueError(f"Transaction {transaction_id} not found.")

        customer = CustomerModel.get_by_id(transaction["customer_id"])
        customer_history = CustomerModel.get_transactions(transaction["customer_id"], limit=10)

        # 1. Run Diagnosis Engine
        diag = DiagnosisService.diagnose_failure(transaction, customer_history)

        # 2. Run Risk Scoring
        risk = RiskService.calculate_risk(transaction, customer)

        # 3. Determine Recovery Strategy
        retry_count = int(transaction.get("retry_count", 0))
        recommended_action = RecoveryService.recommend_action(
            risk["risk_score"], diag["diagnosis"], retry_count
        )

        return {
            "transaction_id": transaction_id,
            "customer_id": transaction["customer_id"],
            "customer_name": transaction["customer_name"],
            "amount": transaction["amount"],
            "failure_reason": transaction["failure_reason"],
            "diagnosis": diag["diagnosis"],
            "confidence": diag["confidence"],
            "explanation": diag["explanation"],
            "supporting_factors": diag["supporting_factors"],
            "risk_score": risk["risk_score"],
            "risk_level": risk["risk_level"],
            "contributing_risk_factors": risk["contributing_factors"],
            "recommended_action": recommended_action
        }

    @staticmethod
    def run_agent_demo() -> Dict[str, Any]:
        """
        Executes a complete 60-second animated AI Recovery Demo scenario.
        Selects an active failed transaction or creates a sample target, diagnoses root cause, 
        calculates risk, executes simulated recovery, and updates dashboard metrics.
        """
        # Find an existing failed transaction
        failed_txs = execute_query(
            "SELECT transaction_id FROM transactions WHERE status = 'FAILED' ORDER BY created_at DESC LIMIT 10"
        )

        if failed_txs:
            selected_tx = random.choice(failed_txs)
            target_id = selected_tx["transaction_id"]
        else:
            # Fallback if no failed transactions exist
            all_txs = execute_query("SELECT transaction_id FROM transactions LIMIT 1")
            if not all_txs:
                raise ValueError("No transaction data available for AI recovery demo.")
            target_id = all_txs[0]["transaction_id"]

        # Run full analysis
        analysis = AgentService.analyze_transaction(target_id)

        # Execute recovery simulation
        recovery_result = RecoveryService.simulate_recovery(target_id)

        return {
            "demo_scenario_id": f"DEMO-{uuid.uuid4().hex[:6].upper()}",
            "analysis": analysis,
            "execution": recovery_result,
            "demo_status": "COMPLETED",
            "message": "AI Autonomous Recovery Agent successfully processed failed transaction scenario."
        }