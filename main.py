from src.data_loader import load_data
from src.wave_planning import create_waves
from src.simulation import run_simulation
import pandas as pd

orders, inventory = load_data()

waves = create_waves(orders)

results = run_simulation(waves, inventory)

df = pd.DataFrame(results)
df.to_csv("outputs/results.csv", index=False)

print("Simulation completed. Results saved.")