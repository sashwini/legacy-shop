from . import pricing, stock


def checkout(lines, inventory, journal, coupon=None):
    if not lines:
        return 0
    due = pricing.discounted(pricing.subtotal(lines), coupon)
    stock.reserve(inventory, lines)
    due += pricing.shipping_fee(due)
    journal.append(("SALE", due))
    return due
