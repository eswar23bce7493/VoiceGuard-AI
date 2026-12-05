
import re


class PIIDetector:

    def __init__(self):
        self.patterns = {
            "EMAIL": r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
            "PHONE": r'(?<!\d)(?:\+91[- ]?)?[6-9]\d{9}(?!\d)',
            "CARD": r'(?<!\d)(?:\d[ -]?){13,19}(?!\d)'
        }

    def luhn_check(self, card_number):
        digits = [int(d) for d in card_number if d.isdigit()]

        if not 13 <= len(digits) <= 19:
            return False

        total = 0

        for index, digit in enumerate(reversed(digits)):
            if index % 2 == 1:
                digit *= 2

                if digit > 9:
                    digit -= 9

            total += digit

        return total % 10 == 0

    def detect(self, text):
        findings = []

        for pii_type, pattern in self.patterns.items():
            for match in re.finditer(pattern, text):

                value = match.group()

                if pii_type == "CARD" and not self.luhn_check(value):
                    continue

                findings.append({
                    "type": pii_type,
                    "value": value,
                    "start": match.start(),
                    "end": match.end()
                })

        return sorted(findings, key=lambda item: item["start"])

    def redact(self, text):
        findings = self.detect(text)

        for finding in sorted(
            findings,
            key=lambda item: item["start"],
            reverse=True
        ):
            replacement = f"[{finding['type']} REDACTED]"

            text = (
                text[:finding["start"]]
                + replacement
                + text[finding["end"]:]
            )

        return text
