# RecoverAI — System Architecture & Design Document

This document provides a comprehensive overview of the system architecture, component breakdown, data flow pipeline, and integration patterns powering **RecoverAI**.

---

## 🏛️ System Overview

RecoverAI is structured as an **event-driven, multi-layered micro-architecture** composed of a modern SPA frontend, an API gateway backend, an isolated machine learning diagnostic engine, and persistent storage layers.

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                            FRONTEND LAYER                                   │
│            React 18 + TypeScript + Vite + Tailwind CSS + Recharts           │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │ REST API (JSON / HTTP)
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                            BACKEND API LAYER                                │
│                     Flask REST Gateway + SQLAlchemy                         │
└──────────────┬───────────────────────────────────────────────┬──────────────┘
               │                                               │
               ▼                                               ▼
┌───────────────────────────────┐               ┌─────────────────────────────┐
│         DATA LAYER            │               │      AI ENGINE LAYER        │
│    SQLite DB / JSON Datasets  │               │   Scikit-Learn ML Pipelines │
└───────────────────────────────┘               └─────────────────────────────┘