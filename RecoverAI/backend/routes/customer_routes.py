from flask import Blueprint, request
from backend.models.customer_model import CustomerModel
from backend.utils.helpers import success_response, error_response, paginated_response, get_pagination_params

customer_bp = Blueprint("customer", __name__)

@customer_bp.route("", methods=["GET"])
def get_customers():
    """Endpoint: GET /api/customers - Retrieve paginated list of customers."""
    try:
        page, limit, _ = get_pagination_params(request.args)
        search = request.args.get("search")
        risk_level = request.args.get("risk_level")

        customers = CustomerModel.get_all(page=page, limit=limit, search=search, risk_level=risk_level)
        total = CustomerModel.count_all(search=search, risk_level=risk_level)

        return paginated_response(
            data=customers,
            page=page,
            limit=limit,
            total=total,
            message="Customers retrieved successfully."
        )
    except Exception as e:
        return error_response(f"Failed to fetch customers: {str(e)}", status_code=500)

@customer_bp.route("/<string:customer_id>", methods=["GET"])
def get_customer_detail(customer_id: str):
    """Endpoint: GET /api/customers/<customer_id> - Retrieve single customer profile and transaction history."""
    try:
        customer = CustomerModel.get_by_id(customer_id)
        if not customer:
            return error_response(f"Customer '{customer_id}' not found.", status_code=404)

        history = CustomerModel.get_transactions(customer_id, limit=20)

        return success_response(
            data={
                "customer": customer,
                "transaction_history": history
            },
            message="Customer profile retrieved successfully."
        )
    except Exception as e:
        return error_response(f"Failed to fetch customer profile: {str(e)}", status_code=500)