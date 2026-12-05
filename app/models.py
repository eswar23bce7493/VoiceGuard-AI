
from pydantic import BaseModel
from typing import List, Optional

class Message(BaseModel):
    message_id: str
    sender: str
    text: str

class Conversation(BaseModel):
    conversation_id: str
    messages: List[Message]

class AuditFinding(BaseModel):
    finding_id: str
    category: str
    severity: str
    description: str
    message_index: int
    value: Optional[str] = None

class AuditResult(BaseModel):
    conversation_id: str
    risk_score: int
    risk_level: str
    findings: List[AuditFinding]
    redacted_messages: List[str]
    invariant_results: List[dict]
