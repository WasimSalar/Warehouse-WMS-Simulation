def picking_strategy(order):
    return {
        "order_id": order['order_id'],
        "method": "Zone Picking" if order['quantity'] > 3 else "Single Order Picking"
    }