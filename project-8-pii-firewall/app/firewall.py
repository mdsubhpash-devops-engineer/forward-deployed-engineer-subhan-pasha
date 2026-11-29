from app.detector import PIIDetector
import json
from datetime import datetime
class PIIFirewall:
    def __init__(self):
        self.detector = PIIDetector()
        self.token_map = {}
        self.counter = 0
    def _token(self, pii_type):
        self.counter += 1
        return f"<{pii_type}_{self.counter}>"
    def redact(self, text, user="user"):
        found = self.detector.scan(text)
        redacted = text
        for f in sorted(found, key=lambda x: x["start"], reverse=True):
            token = self._token(f["type"])
            self.token_map[token] = f["value"]
            redacted = redacted[:f["start"]] + token + redacted[f["end"]:]
        entry = {"time": datetime.now().isoformat(), "user": user, "pii_types": [f["type"] for f in found], "pii_count": len(found), "redacted_prompt": redacted}
        with open("audit_pii.jsonl", "a") as f:
            f.write(json.dumps(entry) + "\n")
        return redacted, found
    def scrub_output(self, output):
        redacted, found = self.redact(output, user="LLM_OUTPUT")
        return redacted
