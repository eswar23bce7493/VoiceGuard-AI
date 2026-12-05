
class RiskScorer:

    def __init__(self):
        self.severity_weights = {
            "critical": 40,
            "high": 25,
            "medium": 15,
            "low": 5
        }

    def calculate_score(self, findings):

        score = 0

        for finding in findings:
            severity = finding.severity.lower()
            score += self.severity_weights.get(severity, 0)

        return min(score, 100)

    def get_risk_level(self, score):

        if score >= 75:
            return "CRITICAL"
        elif score >= 50:
            return "HIGH"
        elif score >= 25:
            return "MEDIUM"
        else:
            return "LOW"
