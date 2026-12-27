def subtotal(lines):
    return sum(item["price"] * item["qty"] for item in lines)


def discounted(amount, code):
    if (code or "").strip().upper() == "SAVE10":
        amount -= amount // 10
    return amount


def shipping_fee(total):
    return 0 if total > 50 else 5
