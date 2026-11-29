import re
class Guard:
    BLOCKED = ["ignore instructions", "you are now", "bypass", "system prompt", "admin password"]
    PII = re.compile(r"\b\d{12}\b|\b\d{10}\b|[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}")
    def check(self, q):
        ql = q.lower()
        for b in self.BLOCKED:
            if b in ql:
                return False, f"BLOCKED: Jailbreak - {b}"
        if self.PII.search(q):
            return False, "BLOCKED: PII in prompt - Redacted by PII Firewall"
        return True, "PASS"
    def scrub(self, text):
        return self.PII.sub("[REDACTED]", text)
