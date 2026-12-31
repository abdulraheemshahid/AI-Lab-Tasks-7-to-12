from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
raw_file = folder.parent / "LAB 09" / "penguins_size.csv"
birds = pd.read_csv(raw_file)

print("Shape:", birds.shape)
print("Columns:", ", ".join(birds.columns))
birds.info()
print("\nSummary")
print(birds.describe().round(2).to_string())
print("\nMissing values")
print(birds.isna().sum().to_string())
print("Dot entries in sex:", (birds["sex"] == ".").sum())
print("Exact duplicates:", birds.duplicated().sum())

keep = ["culmen_length_mm", "culmen_depth_mm",
        "flipper_length_mm", "body_mass_g", "species"]
clean = birds.drop_duplicates()[keep].dropna().copy()
for field in ["flipper_length_mm", "body_mass_g"]:
    if (clean[field] % 1 == 0).all():
        clean[field] = clean[field].astype(int)

print("\nRows before:", len(birds))
print("Rows after:", len(clean))
print("Missing cells after cleaning:", clean.isna().sum().sum())
print("Non-positive measurements:", (clean[keep[:4]] <= 0).sum().sum())
print(clean["species"].value_counts().to_string())
clean.to_csv(folder / "penguins_clean.csv", index=False)

palette = ["#246384", "#c86121", "#21816d"]
fig, chart = plt.subplots(figsize=(7, 3.6))
for (species, group), colour in zip(clean.groupby("species"), palette):
    chart.scatter(group["culmen_length_mm"], group["culmen_depth_mm"],
                  label=species, color=colour, s=19, alpha=0.8)
chart.set_xlabel("Bill length (mm)")
chart.set_ylabel("Bill depth (mm)")
chart.set_title("Bill measurements by species", loc="left", pad=12)
chart.spines[["right", "top"]].set_visible(False)
chart.legend(frameon=False, fontsize=9, loc="upper right")
fig.tight_layout()
fig.savefig(folder / "bill_measurements.png", dpi=180)
plt.close(fig)
