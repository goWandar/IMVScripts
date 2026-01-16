import pandas as pd

# -----------------------
# File paths
# -----------------------
INPUT_CSV = "files/tour_price_imv_groups.csv"
OUTPUT_CSV = "files/imv_groups_aggregated.csv"

# -----------------------
# Load data
# -----------------------
df = pd.read_csv(INPUT_CSV)

# -----------------------
# Group & aggregate
# -----------------------
aggregated_df = (
    df.groupby("imvGroup")
    .agg(
        medianPrice=("pricePerPerson", "median"),
        averagePrice=("pricePerPerson", "mean"),
        minPrice=("pricePerPerson", "min"),
        maxPrice=("pricePerPerson", "max"),
        dataPoints=("pricePerPerson", "count"),
    )
    .reset_index()
)

# -----------------------
# Remove decimals
# -----------------------
price_columns = ["medianPrice", "averagePrice", "minPrice", "maxPrice"]
aggregated_df[price_columns] = aggregated_df[price_columns].round(0).astype(int)

# -----------------------
# Write output
# -----------------------
aggregated_df.to_csv(OUTPUT_CSV, index=False)

print(f"IMV aggregation complete. Output written to {OUTPUT_CSV}")
