
from fastapi import FastAPI, HTTPException
from app.models import Conversation
from app.audit import SafetyAuditEngine

app = FastAPI(
    title="VoiceGuard AI",
    description="AI-powered Conversation Safety Audit System",
    version="1.0"
)

# Engine will be initialized from the Colab notebook
engine = None


@app.get("/")
def home():
    return {
        "message": "Welcome to VoiceGuard AI",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy" if engine is not None else "not initialized",
        "audit_engine": "initialized" if engine is not None else "pending"
    }


@app.post("/audit")
def audit_conversation(conversation: Conversation):
    if engine is None:
        raise HTTPException(
            status_code=503,
            detail="Audit engine is not initialized"
        )

    try:
        result = engine.audit(conversation)
        return result.model_dump()
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
