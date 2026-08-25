# RecoverAI — REST API Documentation

This document specifies the REST API endpoints provided by the **RecoverAI** backend (`backend/app.py`). All requests and responses exchange UTF-8 encoded JSON payloads.

**Base URL:** `http://localhost:5000/api`

---

## 🟢 System Health

### 1. Health Check
Checks backend service availability and database connectivity.

- **URL:** `/health`
- **Method:** `GET`
- **Response `200 OK`:**
```json
{
  "status": "UP",
  "service": "RecoverAI API Engine",
  "version": "1.0.0"
}