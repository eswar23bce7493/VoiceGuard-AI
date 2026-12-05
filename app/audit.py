
from app.models import AuditFinding, AuditResult
from app.policy_engine import PolicyEngine
from app.risk_scorer import RiskScorer
from app.invariant_engine import InvariantEngine


class SafetyAuditEngine:

    def __init__(self, unified_detector):
        self.unified_detector = unified_detector
        self.policy_engine = PolicyEngine()
        self.risk_scorer = RiskScorer()
        self.invariant_engine = InvariantEngine()

    def audit(self, conversation):

        findings = []
        redacted_messages = []

        for index, message in enumerate(conversation.messages):

            # 1. Policy checks
            policy_findings = self.policy_engine.check_message(
                message, index
            )

            for item in policy_findings:
                findings.append(AuditFinding(**item))

            # 2. Unified PII detection
            pii_results = self.unified_detector(message.text)

            # 3. Convert PII results into audit findings
            for item in pii_results:

                category = "PII_" + item["type"]

                findings.append(
                    AuditFinding(
                        finding_id=f"{category}_{index}_{item['start']}",
                        category=category,
                        severity=(
                            "critical"
                            if item["type"] in ["CARD", "CREDIT_DEBIT_CARD"]
                            else "medium"
                        ),
                        description=f"{item['type']} detected",
                        message_index=index,
                        value=item["value"]
                    )
                )

            # 4. Redact all detected PII
            redacted = message.text

            for item in sorted(
                pii_results,
                key=lambda x: x["start"],
                reverse=True
            ):
                replacement = f"[{item['type']} REDACTED]"

                redacted = (
                    redacted[:item["start"]]
                    + replacement
                    + redacted[item["end"]:]
                )

            redacted_messages.append(redacted)

        # 5. Calculate risk
        risk_score = self.risk_scorer.calculate_score(findings)
        risk_level = self.risk_scorer.get_risk_level(risk_score)

        # 6. Run invariant checks
        invariant_results = self.invariant_engine.check_invariants(
            conversation,
            findings,
            risk_score,
            risk_level,
            redacted_messages
        )

        return AuditResult(
            conversation_id=conversation.conversation_id,
            risk_score=risk_score,
            risk_level=risk_level,
            findings=findings,
            redacted_messages=redacted_messages,
            invariant_results=invariant_results
        )
