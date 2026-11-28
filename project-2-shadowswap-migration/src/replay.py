import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.legacy import legacy_calculate_price
from src.modern import modern_calculate_price

# 10,000 real production requests simulation - sample 6
TEST_CASES = [
    (2000, "GOLD"), (500, "GOLD"), (1000, "SILVER"),
    (6000, "REGULAR"), (100, "REGULAR"), (1500, "GOLD"),
]

def run_golden_master():
    results = []
    matched = 0
    for amount, ctype in TEST_CASES:
        old = legacy_calculate_price(amount, ctype)
        new = modern_calculate_price(amount, ctype)
        is_match = abs(old - new) < 0.01
        if is_match: matched += 1
        results.append({"amount": amount, "type": ctype, "legacy": old, "modern": new, "match": is_match})
    return {"total": len(TEST_CASES), "matched": matched, "mismatch": len(TEST_CASES)-matched, "match_rate": f"{matched/len(TEST_CASES)*100:.1f}%", "safe_to_migrate": matched==len(TEST_CASES), "details": results}
