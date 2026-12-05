# VoiceGuard AI

### Unified Conversation Safety Audit System

VoiceGuard AI is an AI-assisted conversation safety auditing project designed to identify sensitive information, detect potentially unsafe agent statements, calculate conversation risk, and redact detected personal information.

## Features

- Rule-based PII detection for emails, Indian phone numbers, and valid payment card numbers.
- Policy auditing for potentially unsafe agent statements.
- Severity-based risk scoring from 0 to 100.
- Risk classification: LOW, MEDIUM, HIGH, and CRITICAL.
- Automatic PII redaction.
- Six invariant validation checks.
- FastAPI backend.
- Streamlit frontend.

## Technologies Used

- Python
- FastAPI
- Streamlit
- Pydantic
- Pandas
- Requests
- Regular Expressions

## Project Structure

VoiceGuardAI/
- app/
  - audit.py
  - invariant_engine.py
  - models.py
  - pii_detector.py
  - policy_engine.py
  - risk_scorer.py
- main.py
- streamlit_app.py
- requirements.txt
- .gitignore

## Installation

Clone the repository:

    git clone https://github.com/eswar23bce7493/VoiceGuard-AI.git
    cd VoiceGuard-AI

Install dependencies:

    pip install -r requirements.txt

## Running the Application

Start the FastAPI backend:

    uvicorn main:app --reload

API documentation:

http://127.0.0.1:8000/docs

Start the Streamlit frontend in another terminal:

    streamlit run streamlit_app.py

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /health | Backend health |
| POST | /audit | Conversation audit |

## Risk Scoring

| Severity | Weight |
|---|---:|
| Critical | 40 |
| High | 25 |
| Medium | 15 |
| Low | 5 |

The total score is capped at 100.

| Score | Risk Level |
|---|---|
| 0-24 | LOW |
| 25-49 | MEDIUM |
| 50-74 | HIGH |
| 75-100 | CRITICAL |

## Invariant Checks

1. RISK_SCORE_RANGE
2. CRITICAL_VIOLATION_PRESERVATION
3. VALID_MESSAGE_REFERENCES
4. CUSTOMER_MESSAGE_PROTECTION
5. PII_REDACTION
6. RISK_LEVEL_CONSISTENCY

## Important Initialization Note

The current main.py initializes the audit engine as None. Therefore, the /audit endpoint returns HTTP 503 until a compatible unified PII detector is initialized and supplied to SafetyAuditEngine.

This repository currently contains the rule-based PII detector. The separate BERT/unified detector integration and model checkpoint are not included in this release.

## Current Project Status

This repository contains the core source-code implementation. Standalone audit-engine initialization and unified BERT detector integration are pending.

## Author

Sai Eswar Bodicherla

GitHub: https://github.com/eswar23bce7493

---

VoiceGuard AI - Building safer and more reliable conversations.
