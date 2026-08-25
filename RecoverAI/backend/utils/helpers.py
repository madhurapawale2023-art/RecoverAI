from typing import Any, Dict, List, Optional, Tuple
from flask import jsonify

def success_response(data: Any = None, message: str = "Request completed successfully", status_code: int = 200):
    """Standardized success JSON response format."""
    return jsonify({
        "success": True,
        "data": data,
        "message": message
    }), status_code

def error_response(message: str = "An error occurred", status_code: int = 400, data: Any = None):
    """Standardized error JSON response format."""
    return jsonify({
        "success": False,
        "data": data,
        "message": message
    }), status_code

def paginated_response(data: List[Any], page: int, limit: int, total: int, message: str = "Data retrieved successfully"):
    """Standardized paginated list JSON response format."""
    return jsonify({
        "success": True,
        "data": data,
        "meta": {
            "page": page,
            "limit": limit,
            "total": total,
            "total_pages": (total + limit - 1) // limit if limit > 0 else 1
        },
        "message": message
    }), 200

def get_pagination_params(args: Dict[str, Any], default_page: int = 1, default_limit: int = 20) -> Tuple[int, int, int]:
    """Extracts and validates page, limit, and offset parameters from query args."""
    try:
        page = max(1, int(args.get("page", default_page)))
    except (ValueError, TypeError):
        page = default_page

    try:
        limit = max(1, min(100, int(args.get("limit", default_limit))))
    except (ValueError, TypeError):
        limit = default_limit

    offset = (page - 1) * limit
    return page, limit, offset