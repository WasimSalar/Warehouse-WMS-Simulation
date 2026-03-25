from src.allocation import allocate_orders_to_inventory

def run_simulation(waves, inventory_df):
    all_results = []

    # Flatten waves into a single DataFrame to preserve priority order
    orders_flat = []
    for priority, orders in waves.items():
        orders_flat.extend(orders)
    orders_df = pd.DataFrame(orders_flat)

    # Run allocation
    allocation_results = allocate_orders_to_inventory(orders_df, inventory_df)

    # Add picking strategy
    allocation_results['picking_method'] = allocation_results['allocated_qty'].apply(
        lambda x: 'Zone Picking' if x > 3 else 'Single Order Picking'
    )

    return allocation_results