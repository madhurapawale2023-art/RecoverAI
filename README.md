# RecoverAI — Autonomous Payment Failure Recovery Platform

![RecoverAI Platform](https://img.shields.io/badge/Status-Active-brightgreen)
![Python](https://img.shields.io/badge/Backend-Flask%20%7C%20Scikit--Learn-blue)
![Frontend](https://img.shields.io/badge/Frontend-React%20%7C%20Vite%20%7C%20Tailwind-61dafb)

**RecoverAI** is an AI-powered financial payment recovery platform. It automatically diagnoses failed transactions, computes dynamic risk scores, and utilizes Machine Learning models to execute automated payment recovery workflows.

---

## 🏗️ Project Architecture & Directory Structure

```text
RecoverAI_structure/
├── ai/                      # AI Engine, Feature Engineering & Predictions
│   ├── data_preprocessing.py
│   ├── failure_diagnosis.py
│   ├── feature_engineering.py
│   ├── model_training.py
│   ├── recovery_prediction.py
│   └── risk_prediction.py
├── backend/                 # Flask REST API & SQLite DB Setup
│   ├── app.py
│   └── requirements.txt
├── frontend/                # React (TypeScript) + Vite + Tailwind CSS
│   ├── src/
│   │   ├── components/      # UI Layout (Sidebar, Navbar, Cards)
│   │   ├── pages/           # Dashboard, Transactions, AI Demo
│   │   ├── services/        # Axios API Client
│   │   └── types/           # TypeScript Definitions
│   ├── index.html
│   ├── package.json
│   ├── tailwind.config.js
│   └── tsconfig.json
├── data/                    # Raw, Processed & Sample Datasets
│   ├── raw/
│   ├── processed/
│   └── sample/
├── trained_models/          # ML Model Binaries (.pkl) & Metadata
├── tests/                   # PyTest Automated Unit & Integration Tests
└── README.md
