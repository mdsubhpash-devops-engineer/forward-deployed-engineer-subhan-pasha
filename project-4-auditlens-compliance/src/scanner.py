import re
def scan_text(text):
    findings = []
    # SSN - 123-45-6789
    if re.search(r"\d{3}-\d{2}-\d{4}", text):
        findings.append({"type": "SSN", "severity": "CRITICAL", "rule": "HIPAA/GDPR - SSN must not be stored in plain text"})
    # Credit Card - 16 digits
    if re.search(r"\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}", text):
        findings.append({"type": "CREDIT_CARD", "severity": "CRITICAL", "rule": "PCI-DSS - Card data must be encrypted"})
    # Email
    if re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text):
        findings.append({"type": "EMAIL_PII", "severity": "MEDIUM", "rule": "GDPR - Email is PII, needs consent"})
    # Hardcoded Password
    if re.search(r"password\s*=\s*[\"'][^\"']+[\"']", text, re.I):
        findings.append({"type": "HARDCODED_PASSWORD", "severity": "HIGH", "rule": "SOC2 - Secrets must be in Vault, not code"})
    # API Key
    if re.search(r"api[_-]?key\s*=\s*[\"'][^\"']+[\"']", text, re.I):
        findings.append({"type": "API_KEY_LEAK", "severity": "HIGH", "rule": "SOC2 - API Key leaked in code"})
    score = 100 - len(findings)*20
    if score < 0: score = 0
    status = "PASS" if score >= 80 else "FAIL - Audit Blocked" if score < 50 else "NEEDS REVIEW"
    return {"risk_score": score, "status": status, "violations": len(findings), "findings": findings}
