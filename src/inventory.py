def allocate_inventory(order, inventory):
    sku = order['sku']
    qty_needed = order['quantity']

    stock = inventory[inventory['sku'] == sku]

    if not stock.empty and stock.iloc[0]['quantity'] >= qty_needed:
        inventory.loc[inventory['sku'] == sku, 'quantity'] -= qty_needed
        return True
    return False