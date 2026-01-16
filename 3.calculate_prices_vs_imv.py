import pandas as pd

# -----------------------
# File paths
# -----------------------
PRICE_CSV = "files/tour_price_imv_groups.csv"
IMV_CSV = "files/imv_groups_aggregated.csv"
OUTPUT_CSV = "files/tour_prices_vs_imv.csv"

# -----------------------
# Load data
# -----------------------
prices_df = pd.read_csv(PRICE_CSV)
imv_df = pd.read_csv(IMV_CSV)

# -----------------------
# Merge on imvGroup to get medianPrice (IMV)
# -----------------------
merged_df = prices_df.merge(
    imv_df[["imvGroup", "medianPrice"]],
    on="imvGroup",
    how="left"
)

# -----------------------
# Calculate percentage difference vs IMV
# pctDiffVsIMV = (pricePerPerson - medianPrice) / medianPrice * 100
# -----------------------
merged_df["priceVsIMV_pct"] = ((merged_df["pricePerPerson"] - merged_df["medianPrice"]) 
                                / merged_df["medianPrice"] * 100).round(0).astype(int)

# -----------------------
# Map percentage difference to badge
# -----------------------
def map_badge(pct):
    if pct <= -10:
        return "Great Value"
    elif -10 < pct <= -5:
        return "Good Deal"
    elif -5 < pct <= 10:
        return "Fair Price"
    elif 10 < pct <= 20:
        return "High Price"
    else:  # > 20
        return "Overpriced"

merged_df["priceVsIMV_badge"] = merged_df["priceVsIMV_pct"].apply(map_badge)

# -----------------------
# Output final CSV
# -----------------------
final_df = merged_df[["priceId", "pricePerPerson", "imvGroup", "medianPrice", "priceVsIMV_pct", "priceVsIMV_badge"]]

final_df.to_csv(OUTPUT_CSV, index=False)

print(f"Price comparison vs IMV complete. Output written to {OUTPUT_CSV}")
