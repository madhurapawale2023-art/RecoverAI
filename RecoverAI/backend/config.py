import os
from pathlib import Path

# Base Directory definition
BASE_DIR = Path(__file__).resolve().parent.parent

class Config:
    """Base configuration class with environment defaults."""
    SECRET_KEY = os.getenv("SECRET_KEY", "recoverai-secret-key-2026-production")
    
    # Flask configuration (Shifted to 5001 to avoid Live Server port 5500 conflict)
    FLASK_HOST = os.getenv("FLASK_HOST", "127.0.0.1")
    FLASK_PORT = int(os.getenv("FLASK_PORT", 5001))
    PORT = FLASK_PORT  # Alias for compatibility with app.py
    DEBUG = os.getenv("FLASK_DEBUG", "1") == "1"
    
    # Database path
    DATABASE_PATH = os.path.join(BASE_DIR, os.getenv("DATABASE_PATH", "database/recoverai.db"))
    SCHEMA_PATH = os.path.join(BASE_DIR, "database", "schema.sql")
    
    # Machine Learning artifact paths
    MODEL_DIR = os.path.join(BASE_DIR, "trained_models")
    RISK_MODEL_PATH = os.path.join(MODEL_DIR, "risk_model.joblib")
    RECOVERY_MODEL_PATH = os.path.join(MODEL_DIR, "recovery_model.joblib")
    
    # CORS Origin
    CORS_ORIGIN = os.getenv("CORS_ORIGIN", "http://localhost:5173")