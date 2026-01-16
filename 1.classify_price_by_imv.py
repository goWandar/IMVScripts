import pandas as pd

# -----------------------
# File paths
# -----------------------
TOURS_CSV = "files/tours_rows.csv"
PRICES_CSV = "files/tour_prices_rows.csv"
COUNTRIES_CSV = "files/countries_rows.csv"
OUTPUT_CSV = "files/tour_price_imv_groups.csv"

# -----------------------
# Load CSVs
# -----------------------
tours_df = pd.read_csv(TOURS_CSV)
prices_df = pd.read_csv(PRICES_CSV)
countries_df = pd.read_csv(COUNTRIES_CSV)

# -----------------------
# Prepare / clean data
# -----------------------
tours_df = tours_df.rename(columns={"id": "tourId"})
countries_df = countries_df.rename(columns={"id": "countryId"})
prices_df = prices_df.rename(columns={"id": "priceId"})

tours_df["accommodationType"] = tours_df["accommodationType"].fillna("")
prices_df["seasonName"] = prices_df["seasonName"].fillna("")

# -----------------------
# Join: TourPrice → Tour
# -----------------------
prices_with_tours = prices_df.merge(
    tours_df[["tourId", "countryId", "durationInDays", "accommodationType"]],
    on="tourId",
    how="left",
)

# -----------------------
# Join: → Country
# -----------------------
full_df = prices_with_tours.merge(
    countries_df[["countryId", "name"]],
    on="countryId",
    how="left",
)

full_df = full_df.rename(columns={"name": "countryName"})

# -----------------------
# Build IMV Group
# -----------------------
full_df["imvGroup"] = (
    full_df["countryName"].astype(str)
    + "_"
    + full_df["durationInDays"].astype(str)
    + "_"
    + full_df["accommodationType"].astype(str)
    + "_"
    + full_df["numOfPeople"].astype(str)
    + "_"
    + full_df["seasonName"].astype(str)
)

# -----------------------
# Final output
# -----------------------
output_df = full_df[["priceId", "pricePerPerson", "imvGroup"]]

output_df.to_csv(OUTPUT_CSV, index=False)

print(f"IMV grouping complete. Output written to {OUTPUT_CSV}")
