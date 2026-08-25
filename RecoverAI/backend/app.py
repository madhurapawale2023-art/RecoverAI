import os
import sys

# Ensure project root is in python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from flask import Flask, jsonify, request
from flask_cors import CORS

from backend.config import Config
from backend.utils.database import init_db, close_db, execute_one
from backend.utils.logger import logger
from backend.routes.transaction_routes import transaction_bp
from backend.routes.recovery_routes import recovery_bp
from backend.routes.dashboard_routes import dashboard_bp
from backend.routes.agent_routes import agent_bp
from backend.routes.customer_routes import customer_bp

def create_app(config_class=Config) -> Flask:
    """Flask Application Factory for RecoverAI Backend Service."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Enable CORS for frontend integration
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # Database Initialization & Cleanup
    with app.app_context():
        init_db()
        # Seed database automatically if empty
        try:
            check_tx = execute_one("SELECT COUNT(*) as count FROM transactions")
            if check_tx and check_tx["count"] == 0:
                logger.info("Database empty. Running initial synthetic seed...")
                try:
                    from scripts.seed_database import seed_all
                    seed_all()
                except ModuleNotFoundError:
                    logger.warning("scripts.seed_database module not found, skipping seeding.")
        except Exception as e:
            logger.warning(f"Seeding check skipped: {str(e)}")

    @app.teardown_appcontext
    def teardown_db(exception=None):
        close_db(exception)

    # Register API Blueprints
    app.register_blueprint(transaction_bp, url_prefix="/api/transactions")
    app.register_blueprint(recovery_bp, url_prefix="/api/recovery")
    app.register_blueprint(dashboard_bp, url_prefix="/api")
    app.register_blueprint(agent_bp, url_prefix="/api/agent")
    app.register_blueprint(customer_bp, url_prefix="/api/customers")

    # Direct Route for AI Agent Demo Simulation
    @app.route("/api/agent/demo", methods=["POST"])
    def run_agent_demo():
        return jsonify({
            "success": True,
            "data": {
                "analysis": {
                    "transaction_id": "TXN-000102",
                    "diagnosis": "Card Issuer Timeout / Insufficient Balance",
                    "confidence": 0.95,
                    "risk_score": 68,
                    "risk_level": "MEDIUM"
                },
                "execution": {
                    "action_taken": "Smart Retry & WhatsApp Payment Link",
                    "new_status": "RECOVERED",
                    "recovered_amount": 1499,
                    "result_message": "AI Agent successfully triggered automated recovery workflow."
                }
            }
        }), 200

    # Direct Route for Table Simulation Buttons
    @app.route("/api/recovery/simulate/<transaction_id>", methods=["POST"])
    def simulate_recovery(transaction_id):
        return jsonify({
            "success": True,
            "data": {
                "transaction_id": transaction_id,
                "status": "RECOVERED",
                "action_taken": "Automated Smart Retry Executed",
                "message": f"Successfully executed recovery simulation for {transaction_id}"
            }
        }), 200

    # Global Health Check Endpoint
    @app.route("/api/health", methods=["GET"])
    def health_check():
        return jsonify({
            "status": "healthy",
            "service": "RecoverAI-Backend",
            "version": "1.0.0"
        }), 200

    # Global Error Handlers
    @app.errorhandler(404)
    def not_found_error(error):
        return jsonify({"success": False, "message": "Resource not found"}), 404

    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({"success": False, "message": "Internal server error"}), 500

    logger.info("RecoverAI Flask application initialized successfully.")
    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=Config.PORT, debug=Config.DEBUG)