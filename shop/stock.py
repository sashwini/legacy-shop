def reserve(stock, lines):
    for line in lines:
        sku = line["sku"]
        qty = line["qty"]
        if qty <= 0:
            raise ValueError("invalid quantity")
        if stock.get(sku, 0) < qty:
            raise ValueError("out of stock: " + sku)
        stock[sku] -= qty
