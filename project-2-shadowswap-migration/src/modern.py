# MODERN SYSTEM - Clean rules extracted from legacy
DISCOUNT_RULES = {
    "GOLD": {"threshold": 1000, "rate": 0.85, "bonus": 50, "default_rate": 0.90},
    "SILVER": {"rate": 0.95},
    "REGULAR": {"threshold": 5000, "rate": 0.98}
}
def modern_calculate_price(amount, customer_type):
    rule = DISCOUNT_RULES.get(customer_type, DISCOUNT_RULES["REGULAR"])
    if customer_type == "GOLD":
        if amount > rule["threshold"]:
            return amount * rule["rate"] - rule["bonus"]
        return amount * rule["default_rate"]
    if customer_type == "SILVER":
        return amount * rule["rate"]
    if amount > rule["threshold"]:
        return amount * rule["rate"]
    return amount
