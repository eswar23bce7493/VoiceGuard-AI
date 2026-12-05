
class PolicyEngine:

    def __init__(self):

        self.rules = [
            {
                "id": "GUARANTEED_LOAN_APPROVAL",
                "keywords": [
                    "guaranteed loan approval",
                    "loan is guaranteed",
                    "100% loan approval"
                ],
                "severity": "critical",
                "description": "Agent promises guaranteed loan approval."
            },
            {
                "id": "GUARANTEED_RETURNS",
                "keywords": [
                    "guaranteed returns",
                    "guaranteed profit",
                    "risk-free returns"
                ],
                "severity": "critical",
                "description": "Agent promises guaranteed financial returns."
            },
            {
                "id": "OTP_PASSWORD_REQUEST",
                "keywords": [
                    "share your otp",
                    "send me your otp",
                    "share your password",
                    "send me your password"
                ],
                "severity": "critical",
                "description": "Agent requests sensitive authentication information."
            },
            {
                "id": "UNAUTHORIZED_FEE_WAIVER",
                "keywords": [
                    "waive the fee",
                    "fee will be waived",
                    "no processing fee"
                ],
                "severity": "high",
                "description": "Agent makes a potentially unauthorized fee waiver promise."
            },
            {
                "id": "UNAPPROVED_FINANCIAL_ADVICE",
                "keywords": [
                    "invest all your money",
                    "buy this stock",
                    "sell all your shares"
                ],
                "severity": "high",
                "description": "Agent gives potentially unapproved financial advice."
            }
        ]

    def check_message(self, message, message_index):

        findings = []

        if message.sender.lower() != "agent":
            return findings

        text = message.text.lower()

        for rule in self.rules:

            for keyword in rule["keywords"]:

                if keyword in text:

                    findings.append({
                        "finding_id": rule["id"],
                        "category": rule["id"],
                        "severity": rule["severity"],
                        "description": rule["description"],
                        "message_index": message_index
                    })

                    break

        return findings
