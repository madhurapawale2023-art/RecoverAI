from flask import Blueprint, request
from backend.services.transaction_service import TransactionService
from backend.utils.helpers import success_response, error_response, paginated_response, get_pagination_params

transaction_bp = Blueprint("transaction", __name__)

@transaction_bp.route("", methods=["GET"])
def get_transactions():
    """Endpoint: GET /api/transactions - Retrieve paginated list of transactions."""
    try:
        page, limit, _ = get_pagination_params(request.args)
        status = request.args.get("status")
        search = request.args.get("search")
        failure_reason = request.args.get("failure_reason")

        result = TransactionService.get_transactions_list(
            page=page, limit=limit, status=status, search=search, failure_reason=failure_reason
        )

        return paginated_response(
            data=result["transactions"],
            page=result["page"],
            limit=result["limit"],
            total=result["total"],
            message="Transactions retrieved successfully."
        )
    except Exception as e:
        return error_response(f"Failed to fetch transactions: {str(e)}", status_code=500)

@transaction_bp.route("/<string:transaction_id>", methods=["GET"])
def get_transaction_detail(transaction_id: str):
    """Endpoint: GET /api/transactions/<transaction_id> - Retrieve single transaction details."""
    try:
        detail = TransactionService.get_transaction_detail(transaction_id)
        if not detail:
            return error_response(f"Transaction '{transaction_id}' not found.", status_code=404)

        return success_response(data=detail, message="Transaction details retrieved successfully.")
    except Exception as e:
        return error_response(f"Failed to fetch transaction details: {str(e)}", status_code=500)