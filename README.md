## Tour Price vs. Instant Market Value (IMV) Calculation Documentation

This set of Python scripts calculates the Instant Market Value (IMV) for tour prices based on key tour attributes and determines how much individual tour prices deviate from this market value.

### Initial Data Source

All initial CSV files (`tours_rows.csv`, `tour_prices_rows.csv`, `countries_rows.csv`) are sourced from **Supabase tables** and are assumed to be exported into the `files/` directory.

---

### Step 1: Group Tour Prices by IMV Attributes

**Script: `1.classify_price_by_imv.py`**

**Goal:** Merge tours, prices, and country data. Create a unique string (`imvGroup`) to identify comparable tours based on their key attributes: **Country**, **Duration**, **Accommodation Type**, **Number of People**, and **Season Name**.

**Process Breakdown:**

1.  **Load Data:** Reads the three input CSV files.
2.  **Merge Data:** Performs sequential left joins to combine prices with tour and country attributes. 
3.  **Create IMV Group Key:** Concatenates the key attributes into the `imvGroup` string:
    *Example: `countryName_durationInDays_accommodationType_numOfPeople_seasonName`*
4.  **Output:** Writes the `priceId`, `pricePerPerson`, and `imvGroup` to `files/tour_price_imv_groups.csv`.

**Example Output**
| priceId | pricePerPerson | imvGroup                       |
| ------- | -------------- | ------------------------------ |
| 1       | 1150           | Tanzania_4_lodge_2_            |
| 2       | 940            | Tanzania_4_lodge_3_            |
| 3       | 830            | Tanzania_4_lodge_4_            |
| 4       | 1650           | Tanzania_5_mixed_2_High Season |
| 5       | 1455           | Tanzania_5_mixed_3_High Season |
| 6       | 1280           | Tanzania_5_mixed_4_High Season |

## Step 2: Aggregate IMV Groups

**Script:** `2.aggregate_imv_groups.py`  

**Goal:** Calculate the central tendency (median/average) and range (min/max) of prices for each unique group. The **Median Price** serves as the **Instant Market Value (IMV)**.

**Process Breakdown:**

1. **Load Data**  
   Reads the grouped price list from Step 1 (`files/tour_price_imv_groups.csv`).

2. **Group and Aggregate**  
   Groups the data by `imvGroup` to calculate:  
   - `medianPrice` (IMV)  
   - `averagePrice`  
   - `minPrice`  
   - `maxPrice`  
   - `dataPoints` (count)

3. **Output**  
   Writes the aggregated IMV data to `files/imv_groups_aggregated.csv`.


**Example Output**

| imvGroup                       | medianPrice | averagePrice | minPrice | maxPrice | dataPoints |
| ------------------------------ | ----------- | ------------ | -------- | -------- | ---------- |
| Tanzania_4_lodge_2_            | 1150        | 1150         | 1150     | 1150     | 3          |
| Tanzania_4_lodge_3_            | 940         | 940          | 940      | 940      | 2          |
| Tanzania_4_lodge_4_            | 830         | 830          | 830      | 830      | 1          |
| Tanzania_5_mixed_2_High Season | 1650        | 1650         | 1650     | 1650     | 1          |
| Tanzania_5_mixed_3_High Season | 1455        | 1455         | 1455     | 1455     | 5          |
| Tanzania_5_mixed_4_High Season | 1280        | 1280         | 1280     | 1280     | 6          |

## Step 3: Calculate Price Difference vs. IMV

**Script:** `3.calculate_prices_vs_imv.py`  

**Goal:** Compare each tour's price against its group's `medianPrice` (IMV), determine the percentage difference, and assign a value rating badge.

**Process Breakdown:**

1. **Load Data**  
   Reads the grouped prices and the aggregated IMV data.

2. **Merge IMV**  
   Joins the two DataFrames on `imvGroup` to attach the `medianPrice` (IMV) to every individual price record.

3. **Calculate Percentage Difference**  
   Calculates the difference of the individual price against the median IMV:  

   $$
   \text{priceVsIMV\_pct} = \frac{\text{pricePerPerson} - \text{medianPrice}}{\text{medianPrice}} \times 100
   $$

4. **Map to Badge**  
   A custom function assigns a descriptive value badge based on the percentage difference:

| % Difference (`priceVsIMV_pct`) | Badge (`priceVsIMV_badge`) |
| ------------------------------- | -------------------------- |
| ≤ -10%                          | Great Value                |
| > -10% to ≤ -5%                 | Good Deal                  |
| > -5% to ≤ 10%                  | Fair Price                 |
| > 10% to ≤ 20%                  | High Price                 |
| > 20%                           | Overpriced                 |

5. **Output:** Writes the final comparison data, including the price, IMV, percentage difference, and badge, to files/tour_prices_vs_imv.csv.

This CSV will then be used to insert the IMV-related data into the `TourPrice` table in the database.


**Example Output**

| priceId | pricePerPerson | imvGroup                       | medianPrice | priceVsIMV_pct | priceVsIMV_badge |
| ------- | -------------- | ------------------------------ | ----------- | -------------- | ---------------- |
| 3       | 830            | Tanzania_4_lodge_4_            | 880         | -6             | Good Deal        |
| 4       | 1650           | Tanzania_5_mixed_2_High Season | 1800        | -8             | Good Deal        |
| 5       | 1455           | Tanzania_5_mixed_3_High Season | 1580        | -8             | Good Deal        |
| 6       | 1280           | Tanzania_5_mixed_4_High Season | 1430        | -10            | Great Value      |
| 7       | 1530           | Tanzania_5_mixed_2_Low Season  | 1680        | -9             | Good Deal        |
| 8       | 1330           | Tanzania_5_mixed_3_Low Season  | 1515        | -12            | Great Value      |
| 9       | 1160           | Tanzania_5_mixed_4_Low Season  | 1315        | -12            | Great Value      |
