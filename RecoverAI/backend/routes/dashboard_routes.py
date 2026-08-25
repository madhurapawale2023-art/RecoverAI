from flask import Blueprint, request
from backend.utils.database import execute_query, execute_one
from backend.utils.helpers import success_response, error_response

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/dashboard/stats", methods=["GET"])
def get_dashboard_stats():
    """Endpoint: GET /api/dashboard/stats - Executive metrics, KPI summaries, and chart datasets."""
    try:
        # 1. Total Metrics
        total_tx = execute_one("SELECT COUNT(*) as count, COALESCE(SUM(amount), 0) as total_volume FROM transactions")
        failed_tx = execute_one("SELECT COUNT(*) as count, COALESCE(SUM(amount), 0) as total_volume FROM transactions WHERE status = 'FAILED'")
        recovered_tx = execute_one("SELECT COUNT(*) as count, COALESCE(SUM(amount), 0) as total_volume FROM transactions WHERE status = 'RECOVERED'")

        total_count = total_tx["count"] if total_tx else 0
        failed_volume = failed_tx["total_volume"] if failed_tx else 0.0
        recovered_volume = recovered_tx["total_volume"] if recovered_tx else 0.0

        recovery_rate = (recovered_tx["count"] / failed_tx["count"] * 100) if failed_tx and failed_tx["count"] > 0 else 0.0

        # 2. Failure Reason Distribution
        failure_reasons = execute_query("""
            SELECT failure_reason, COUNT(*) as count, COALESCE(SUM(amount), 0) as total_amount
            FROM transactions
            WHERE status IN ('FAILED', 'RECOVERED')
            GROUP BY failure_reason
            ORDER BY count DESC
        """)

        # 3. Monthly Recovery Performance Trend
        monthly_trend = execute_query("""
            SELECT strftime('%Y-%m', created_at) as month,
                   COUNT(CASE WHEN status = 'FAILED' THEN 1 END) as failed_count,
                   COUNT(CASE WHEN status = 'RECOVERED' THEN 1 END) as recovered_count,
                   COALESCE(SUM(CASE WHEN status = 'RECOVERED' THEN amount ELSE 0 END), 0) as recovered_amount
            FROM transactions
            GROUP BY month
            ORDER BY month ASC
            LIMIT 12
        """)

        # 4. Customer Risk Distribution Breakdown
        risk_distribution = execute_query("""
            SELECT risk_level, COUNT(*) as count
            FROM customers
            GROUP BY risk_level
        """)

        return success_response(
            data={
                "summary": {
                    "total_transactions": total_count,
                    "failed_volume": failed_volume,
                    "recovered_volume": recovered_volume,
                    "recovery_rate_percentage": round(recovery_rate, 2),
                    "active_recovery_cases": failed_tx["count"] if failed_tx else 0
                },
                "failure_reasons": failure_reasons,
                "monthly_trend": monthly_trend,
                "risk_distribution": risk_distribution
            },
            message="Dashboard summary metrics retrieved successfully."
        )
    except Exception as e:
        return error_response(f"Failed to fetch dashboard metrics: {str(e)}", status_code=500)