import re
class PIIDetector:
    def __init__(self):
        self.patterns = {
            "EMAIL": re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"),
            "PHONE_IN": re.compile(r"\b[6-9]\d{9}\b"),
            "AADHAAR": re.compile(r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}\b"),
            "PAN": re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b"),
            "API_KEY_OPENAI": re.compile(r"sk-[a-zA-Z0-9]{20,}"),
            "CREDIT_CARD": re.compile(r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}\b"),
        }
    def scan(self, text):
        found = []
        for pii_type, pattern in self.patterns.items():
            for m in pattern.finditer(text):
                found.append({"type": pii_type, "value": m.group(0), "start": m.start(), "end": m.end()})
        return found
