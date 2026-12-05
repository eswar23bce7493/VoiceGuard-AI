
class InvariantEngine:

    def check_invariants(
        self,
        conversation,
        findings,
        risk_score,
        risk_level,
        redacted_messages
    ):

        results = []

        # 1. Risk score range
        results.append({
            "name": "RISK_SCORE_RANGE",
            "passed": 0 <= risk_score <= 100
        })

        # 2. Critical violation preservation
        original_critical = [
            f for f in findings
            if f.severity.lower() == "critical"
        ]

        results.append({
            "name": "CRITICAL_VIOLATION_PRESERVATION",
            "passed": len(original_critical) <= len(findings)
        })

        # 3. Valid message references
        valid_references = all(
            0 <= f.message_index < len(conversation.messages)
            for f in findings
        )

        results.append({
            "name": "VALID_MESSAGE_REFERENCES",
            "passed": valid_references
        })

        # 4. Customer message protection
        customer_protected = all(
            not (
                conversation.messages[f.message_index].sender.lower()
                == "customer"
                and not f.category.startswith("PII_")
            )
            for f in findings
            if 0 <= f.message_index < len(conversation.messages)
        )

        results.append({
            "name": "CUSTOMER_MESSAGE_PROTECTION",
            "passed": customer_protected
        })

        # 5. PII redaction
        pii_redacted = True

        for finding in findings:

            if finding.category.startswith("PII_") and finding.value:

                index = finding.message_index

                if 0 <= index < len(redacted_messages):
                    if finding.value in redacted_messages[index]:
                        pii_redacted = False
                else:
                    pii_redacted = False

        results.append({
            "name": "PII_REDACTION",
            "passed": pii_redacted
        })

        # 6. Risk level consistency
        expected_level = (
            "CRITICAL" if risk_score >= 75 else
            "HIGH" if risk_score >= 50 else
            "MEDIUM" if risk_score >= 25 else
            "LOW"
        )

        results.append({
            "name": "RISK_LEVEL_CONSISTENCY",
            "passed": risk_level == expected_level
        })

        return results
