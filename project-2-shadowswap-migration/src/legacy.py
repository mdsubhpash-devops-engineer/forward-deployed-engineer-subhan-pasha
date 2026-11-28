# LEGACY SYSTEM - 15 years old, undocumented
def legacy_calculate_price(amount, customer_type):
    if customer_type == "GOLD":
        if amount > 1000:
            return amount * 0.85 - 50
        return amount * 0.90
    elif customer_type == "SILVER":
        return amount * 0.95
    else:
        if amount > 5000:
            return amount * 0.98
        return amount
