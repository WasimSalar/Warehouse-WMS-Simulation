import pandas as pd

def load_data():
    orders = pd.read_csv("data/orders.csv")
    inventory = pd.read_csv("data/inventory.csv")
    return orders, inventory