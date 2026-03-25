import pandas as pd

def allocate_orders_to_inventory(orders_df, inventory_df):
    """
    Allocates inventory to orders using a simple first-available SKU/LPN approach.
    Simulates wave planning and allocation logic in a WMS.
    
    Args:
        orders_df (pd.DataFrame): orders with columns ['order_id', 'sku', 'quantity', 'priority']
        inventory_df (pd.DataFrame): inventory with columns ['sku', 'location', 'quantity', 'lpn']
        
    Returns:
        pd.DataFrame: allocation results with ['order_id', 'sku', 'allocated_qty', 'lpn', 'status']
    """
    results = []

    # Sort orders by priority (High > Medium > Low)
    priority_order = {'High': 1, 'Medium': 2, 'Low': 3}
    orders_df['priority_rank'] = orders_df['priority'].map(priority_order)
    orders_df = orders_df.sort_values(by='priority_rank')

    for _, order in orders_df.iterrows():
        sku = order['sku']
        qty_needed = order['quantity']

        # Find available inventory for this SKU
        available_inventory = inventory_df[(inventory_df['sku'] == sku) & (inventory_df['quantity'] > 0)]

        allocated_qty = 0
        allocated_lpns = []

        for idx, stock_row in available_inventory.iterrows():
            stock_qty = stock_row['quantity']
            lpn = stock_row['lpn']

            if qty_needed <= 0:
                break

            qty_to_allocate = min(stock_qty, qty_needed)
            inventory_df.loc[idx, 'quantity'] -= qty_to_allocate
            qty_needed -= qty_to_allocate
            allocated_qty += qty_to_allocate
            allocated_lpns.append(lpn)

        status = 'Complete' if qty_needed == 0 else 'Partial'
        results.append({
            'order_id': order['order_id'],
            'sku': sku,
            'allocated_qty': allocated_qty,
            'lpns': ','.join(allocated_lpns),
            'status': status,
            'priority': order['priority']
        })

    allocation_df = pd.DataFrame(results)
    return allocation_df