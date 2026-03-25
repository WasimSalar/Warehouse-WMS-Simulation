def create_waves(orders):
    waves = {}

    for _, row in orders.iterrows():
        priority = row['priority']
        if priority not in waves:
            waves[priority] = []
        waves[priority].append(row)

    return waves