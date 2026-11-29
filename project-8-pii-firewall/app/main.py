from app.firewall import PIIFirewall
def fake_llm_call(prompt):
    return f"LLM Answer for: {prompt}"
def main():
    print("PII FIREWALL v1.0 - PII LLM ki velladu")
    fw = PIIFirewall()
    tests = [
        "Hi, naa email subhan@gmail.com, naa phone 9876543210 - refund kavali",
        "Naa Aadhaar 1234 5678 9012 - verify chey",
        "Hello, bank timing enti?",
    ]
    for q in tests:
        print(f"\n[USER] {q}")
        redacted, found = fw.redact(q, user="employee_01")
        print(f"[PII] {[f['type'] for f in found]}")
        print(f"[TO LLM] {redacted}")
        print(f"[SAFE OUTPUT] {fw.scrub_output(fake_llm_call(redacted))}")
if __name__ == "__main__":
    main()
