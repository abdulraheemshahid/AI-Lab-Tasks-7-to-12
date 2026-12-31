from pathlib import Path
import pandas as pd

raw_file = Path(__file__).with_name("penguins_size.csv")
penguins = pd.read_csv(raw_file)
measurements = ["culmen_length_mm", "culmen_depth_mm",
                "flipper_length_mm", "body_mass_g"]

print("First five rows")
print(penguins.head().to_string())
print("\nLast five rows")
print(penguins.tail().to_string())
print("\nShape:", penguins.shape)
print("Columns:", ", ".join(penguins.columns))
print("Target: species")
print("Inputs:", ", ".join(measurements))
print("Missing species:", penguins["species"].isna().sum())
print("Rows missing all four measurements:",
      penguins[measurements].isna().all(axis=1).sum())
