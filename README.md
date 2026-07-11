# GTA V Worldwide Sales & Player Analytics (2013–2026)

A data analysis project combining Python, SQL, and Tableau to explore GTA V's
worldwide sales performance and player engagement patterns.

**Pipeline:** Python (cleaning + EDA) → SQL Server (business-question querying)
→ Tableau (dashboards)

## 📊 Live Dashboards

| Dashboard | Business Objective | Link |
|---|---|---|
| **Revenue Drivers** | What drives GTA V revenue across markets, platforms, and channels? | [View on Tableau Public](https://public.tableau.com/app/profile/mamon.mhameed/viz/GTAVRevenueDriversDashboard/Dashboard1) |
| **Engagement & Retention** | What factors improve player engagement and customer retention? | [View on Tableau Public](https://public.tableau.com/app/profile/mamon.mhameed/viz/GTAVEngagementRetentionDashboard/EngagementRetention) |
| **Marketing & Seasonality Effectiveness** | How effective are marketing campaigns, promotions, and seasonal events? | [View on Tableau Public](https://public.tableau.com/app/profile/mamon.mhameed/viz/GTAVMarketingSeasonalityEffectivenessDashboard/MarketingSeasonality) |

Each dashboard is fully interactive — hover over any chart for exact values,
and explore the KPI cards for quick summary metrics.

---

## Dataset Overview

**Rows / Columns**
The dataset contains 14,780 rows and 47 columns (shape: `(14780, 47)`).

**Missing Values**
The vast majority of columns are completely filled with 14,780 non-null values.
Two columns contain missing (null) data:
- `major_sale_event`: 11,348 non-null values (3,432 missing rows)
- `special_event`: 11,436 non-null values (3,344 missing rows)

**Data Types**
- `float64` (18 columns): financial/percentage metrics (e.g. `gross_revenue_usd`, `discount_percentage`)
- `int64` (14 columns): counts, years, and player metrics (e.g. `units_sold`, `peak_concurrent_players`)
- `str` / `object` (15 columns): categorical text data (e.g. `country`, `platform`, `sales_channel`)

**First Observations:**
- **Event-Based Gaps:** Missing data is localized strictly to event tracking
  (`major_sale_event` and `special_event`). This likely means a null value
  simply represents a normal day where no special event or sale was active.
- **Rich Granularity:** The dataset provides a robust mix of structural
  identifiers (IDs, dates, regions) alongside numerical success metrics
  (revenue, player counts, ratings), making it well-suited for deep
  behavioral and financial analysis.

---

## Data Cleaning

The dataset (`gta_v_worldwide_sales_player_analytics_2013_2026.csv`) was
inspected and validated before analysis. Summary of checks performed:

- **Duplicates:** No duplicate rows or duplicate `transaction_id` values found.
- **Missing values:** `major_sale_event` and `special_event` contained nulls
  where no event occurred during that transaction period. These were filled
  with `"None"` to represent the absence of an event explicitly, rather than
  leaving them as NaN.
- **Percentage consistency:** Verified that paired percentage columns sum
  correctly to 100%:
  - `digital_sales_percentage` + `physical_sales_percentage`
  - `weekend_sales_percentage` + `weekday_sales_percentage`
- **Categorical consistency:** Reviewed unique values across all categorical
  columns (`country`, `platform`, `region`, `sales_channel`, `retailer`,
  `currency`, `season`, `release_phase`, `top_game_category`,
  `platform_generation`) — no inconsistent labels, casing issues, or typos
  found.
- **Negative value check:** Confirmed no numeric columns (e.g. `units_sold`,
  `gross_revenue_usd`) contain invalid negative values.
- **Date consistency:** Verified `year`, `month`, and `quarter` values are
  internally consistent with one another across all rows.

**Result:** The dataset required no row removal or correction. It was already
well-structured and consistent, needing only the missing-event fill described
above.

---

## Python EDA (Quick Exploratory Analysis)

### Revenue by Country

Aggregated `gross_revenue_usd` by country to identify top and bottom markets.

**Top revenue-generating countries:**
1. United States — $17,333,665.70
2. Germany — $7,939,889.64
3. United Kingdom — $7,453,671.38
4. China — $6,251,491.31
5. Japan — $5,463,119.67

**Lowest revenue-generating countries:**
- Armenia — $383,796.30
- Myanmar — $289,751.97
- Nepal — $276,056.89
- Fiji — $194,102.41
- Cambodia — $186,420.80

**Observation:** Revenue is heavily concentrated in a small number of major
markets (led by the United States, more than double the next-highest country,
Germany), while smaller/emerging markets contribute comparatively minor
revenue.

### Revenue by Platform

Aggregated `gross_revenue_usd` by platform to compare performance across
console generations.

**Revenue by platform (highest to lowest):**
1. PS4 — $42,251,168.78
2. PC — $41,466,782.89
3. Xbox One — $31,157,289.31
4. PS3 — $20,701,894.44
5. Xbox 360 — $19,431,661.72
6. PS5 — $9,562,151.54
7. Xbox Series X|S — $6,459,036.27

**Observation:** Revenue is dominated by the PS4/PC/Xbox One generation, which
together account for the large majority of total sales. Older platforms (PS3,
Xbox 360) still contributed significant revenue, reflecting GTA V's long tail
across generations. The newest platforms (PS5, Xbox Series X|S) show
noticeably lower revenue — likely due to a shorter time on market rather than
weaker performance.

### Revenue Trend (Year/Month)

Aggregated `gross_revenue_usd` by year, and by year-month, to examine the
sales trajectory over time.

**Revenue by year (highest to lowest):**
1. 2015 — $18,164,618.91
2. 2014 — $17,093,542.09
3. 2017 — $16,458,057.34
4. 2016 — $16,135,850.32
5. 2018 — $14,790,615.81
6. 2021 — $12,645,704.65
7. 2022 — $12,181,055.08
8. 2020 — $10,717,354.38
9. 2019 — $10,333,332.16
10. 2025 — $10,305,900.46
11. 2024 — $10,134,580.28
12. 2023 — $9,741,475.70
13. 2013 — $7,279,862.85
14. 2026 — $5,048,034.92

**Observation:** Revenue peaked in 2014–2017 (the years immediately following
GTA V's original release), then gradually declined and stabilized in the
$10–12M range from 2019 onward. 2013 is lower because it only captures a
partial year (the game released in September 2013). 2026 is also lower, but
likely because it's a partial/incomplete year in the dataset rather than a
real decline.

**Monthly pattern:** At the month level, late-year months (November,
December) consistently show the highest revenue — e.g. November 2014 ($2.6M)
and December 2013/2014 (~$2.2–2.3M) — suggesting a strong holiday-season
effect. This lines up with the `holiday_season` flag in the dataset and is a
good candidate for a seasonal trend chart in Tableau.

### Active Players by Region

Aggregated `estimated_active_players` by region to compare player base size
across geographies.

**Active players by region (highest to lowest):**
1. Europe — 179,105,010
2. Asia — 143,995,455
3. North America — 71,823,049
4. South America — 32,655,488
5. Africa — 22,651,341
6. Oceania — 17,222,886

**Observation:** Europe and Asia together account for the large majority of
active players, far outpacing North America despite the US being the top
single country by revenue. This suggests player volume and revenue don't move
together on a regional basis — likely due to differences in pricing,
discounting, or spending power per player across regions.

### GTA Online vs Story Mode Players

Summed `gta_online_players` and `story_mode_players` across all transactions
to compare engagement between the two core game modes.

**Total players by mode:**
1. GTA Online — 305,192,678
2. Story Mode — 162,159,656

**Observation:** GTA Online players outnumber Story Mode players by nearly
2:1, confirming GTA Online as the dominant long-term engagement driver rather
than the single-player campaign. This aligns with the game's real-world
reputation as a live-service, multiplayer-first title over its lifetime, and
supports the significant `shark_card_revenue_usd` seen as an ongoing
monetization stream tied to GTA Online specifically.

### Playtime Distribution

Examined the distribution of `average_playtime_hours` across all
transactions.

**Summary statistics:**
- Mean: 15.51 hours
- Std Dev: 1.87 hours
- Min: 7.60 hours
- 25th percentile: 14.30 hours
- Median (50th percentile): 15.50 hours
- 75th percentile: 16.80 hours
- Max: 22.50 hours

**Observation:** Average playtime is tightly clustered around 14–17 hours,
with a fairly low standard deviation relative to the mean — indicating
consistent player engagement across most transactions rather than extreme
highs or lows. The narrow range (7.6 to 22.5 hours) suggests this metric is
stable over time and geography, making it a reliable baseline metric rather
than a highly variable one.

### Discount vs Revenue

Calculated the correlation between `discount_percentage` and
`gross_revenue_usd` to assess whether discounting drives higher revenue.

**Correlation coefficient:** 0.019 (essentially no correlation)

**Observation:** Discount percentage shows virtually no linear relationship
with gross revenue — a correlation this close to 0 indicates that
discounting, on its own, does not meaningfully drive revenue up or down in
this dataset. This suggests revenue is likely driven more by other factors.

### Marketing Campaign Impact

Compared average `gross_revenue_usd` for transactions with and without an
active marketing campaign.

**Average revenue by marketing campaign status:**
- No campaign (0): $9,496.53
- With campaign (1): $12,178.52

**Observation:** Transactions during an active marketing campaign show about
a 28% higher average revenue compared to those without one ($12,178.52 vs
$9,496.53). Unlike discounting, marketing campaigns appear to have a real,
measurable positive impact on revenue.

### Refund Rate vs Sales

Calculated the correlation between `refund_rate_percentage` and `units_sold`
to assess whether higher sales volume is associated with higher refund rates.

**Correlation coefficient:** 0.037 (essentially no correlation)

**Observation:** Refund rate shows virtually no linear relationship with
units sold, meaning higher sales volume does not correspond to higher (or
lower) refund rates in this dataset. This is a reassuring finding — it
suggests refund behavior is stable and independent of sales volume, rather
than spiking during high-volume periods (e.g. holiday sales or promotions).

---

## SQL Setup

To extend the project pipeline beyond Python, the cleaned dataset was loaded
into a local SQL Server database for querying practice.

**Steps performed:**

1. **Connected to a local SQL Server instance** using SQL Server Management
   Studio (SSMS) and the SQL Server extension in VS Code, with Windows
   Authentication.
2. **Created a new database** (`GTA_Project`) to hold the dataset.
3. **Imported the cleaned CSV** (`gta_v_cleaned.csv`) into the database using
   SSMS's Import Flat File wizard (Tasks → Import Flat File).
4. **Resolved a data type error** during import: the wizard auto-detected
   `review_count` as `tinyint` (max value 255), which failed on rows
   exceeding that limit (e.g. 271). Fixed by changing the column type to
   `int` in the wizard's column mapping step, and reviewed other numeric
   columns to ensure correct types (`int` for whole numbers, `float`/
   `decimal` for percentages and monetary values).
5. **Verified the import** by confirming the row count matched the source
   dataset (14,780 rows) and spot-checking sample rows.
6. **Renamed the table** from the default (auto-generated from the CSV
   filename) to a cleaner name (`gta_v_sales`) using `sp_rename`.

**Result:** The dataset is now available in SQL Server as the `gta_v_sales`
table within the `GTA_Project` database, ready for SQL querying to mirror and
extend the Python EDA findings.

---

## SQL Analysis

With the dataset loaded into SQL Server (`GTA_Project.dbo.gta_v_sales`), a
set of 18 business-driven SQL queries were written to investigate three core
objectives. Each query ties back to a specific business question and KPI,
mirroring and extending the initial Python EDA.

### Objective 1: What drives GTA V revenue across different markets?

**Business Question:** What factors have the greatest impact on GTA V
revenue across countries, platforms, and sales channels?

**Q1: Which countries generate the highest revenue?**

```sql
Select country,
    SUM(gross_revenue_usd) as total_revenue,
    SUM(dlc_revenue_usd) as total_dlc_revenue,
    SUM(shark_card_revenue_usd) as microtransaction_revenue
From dbo.gta_v_sales
Group By country
Order By total_revenue DESC;
```

**Observation:** Revenue is heavily concentrated in a small number of major
markets, led by the United States at $17.33M — more than double the next
highest country, Germany. Microtransaction revenue (Shark Cards) consistently
outweighs base and DLC revenue across every country.

**Q2: Which regions have the highest average revenue per unit sold?**

```sql
Select region,
    SUM(gross_revenue_usd) as total_revenue,
    SUM(units_sold) as total_units_sold,
    SUM(gross_revenue_usd)/ SUM(units_sold) as AVG_total_revenue
From dbo.gta_v_sales
Group By region
Order By AVG_total_revenue DESC;
```

**Observation:** Revenue-per-unit is remarkably consistent across all regions
($13.20–$13.78), despite large differences in total revenue and volume. This
shows regional revenue differences are driven by volume and purchase behavior
(e.g. microtransactions), not by regional pricing differences.

**Q3: Which platform has the highest revenue?**

```sql
Select platform,
    SUM(gross_revenue_usd) as total_revenue,
    SUM(dlc_revenue_usd) as total_dlc_revenue,
    SUM(shark_card_revenue_usd) as microtransaction_revenue
From dbo.gta_v_sales
Group By platform
Order By total_revenue DESC;
```

**Observation:** PS4 leads in base-game revenue, but PC generates the most
DLC and microtransaction revenue despite lower base revenue than PS4 —
suggesting PC players spend more on ongoing content relative to their initial
purchase.

**Q4: How do digital and physical sales compare?**

```sql
Select sales_channel,
    SUM(gross_revenue_usd) as total_revenue,
    SUM(units_sold) as total_units_sold,
    SUM(gross_revenue_usd)/ SUM(units_sold) as AVG_total_revenue
From dbo.gta_v_sales
Group By sales_channel
Order By AVG_total_revenue DESC;
```

**Observation:** Digital sales dominate by volume and total revenue (9.5M
units, $110.5M), but physical sales earn a higher average revenue per unit
($19.97 vs $11.58) — a smaller but higher-margin channel.

**Q5: How much do discounts influence units sold and total revenue?**

```sql
SELECT 
    CASE 
        WHEN discount_percentage = 0 THEN 'No Discount'
        WHEN discount_percentage BETWEEN 0.01 AND 20 THEN '1-20%'
        WHEN discount_percentage BETWEEN 20.01 AND 40 THEN '21-40%'
        WHEN discount_percentage BETWEEN 40.01 AND 60 THEN '41-60%'
        ELSE '60%+'
    END AS discount_bucket,
    COUNT(*) AS transaction_count,
    SUM(gross_revenue_usd) as total_revenue,
    AVG(gross_revenue_usd) as avg_revenue_per_transaction,
    SUM(units_sold) as total_units_sold
From dbo.gta_v_sales
Group By CASE 
        WHEN discount_percentage = 0 THEN 'No Discount'
        WHEN discount_percentage BETWEEN 0.01 AND 20 THEN '1-20%'
        WHEN discount_percentage BETWEEN 20.01 AND 40 THEN '21-40%'
        WHEN discount_percentage BETWEEN 40.01 AND 60 THEN '41-60%'
        ELSE '60%+'
    END
Order By discount_bucket ASC;
```

**Observation:** Revenue and units sold both peak in the 41-60% discount
range, well above every other bucket. This isn't a straight-line relationship
(overall correlation between discount % and revenue is close to 0) — instead,
there's a "sweet spot" effect where moderate-to-high discounts drive
disproportionately more volume and revenue than no discount or extreme
discounts.

**Q6: Which game editions generate the most revenue?**

```sql
SELECT 
    game_edition,
    SUM(gross_revenue_usd) AS total_revenue,
    SUM(units_sold) AS total_units_sold,
    SUM(gross_revenue_usd) / SUM(units_sold) AS avg_revenue_per_unit,
    SUM(dlc_revenue_usd) AS total_dlc_revenue,
    SUM(shark_card_revenue_usd) AS microtransaction_revenue
FROM dbo.gta_v_sales
GROUP BY game_edition
ORDER BY total_revenue DESC;
```

**Observation:** Standard Edition dominates every metric — highest total
revenue, unit volume, and even highest average revenue per unit. Across all
editions, microtransaction revenue vastly outweighs base and DLC revenue,
reinforcing that GTA Online spending is the primary long-term revenue engine
regardless of edition.

**Business Outcome:** Revenue is driven primarily by purchase volume and
ongoing GTA Online monetization (DLC/Shark Cards), not by pricing or
discounting strategy. Marketing and platform investment should prioritize the
US, PS4/PC, and Standard Edition as the highest-leverage segments, while
using moderate discounting (41-60%) rather than pricing alone to drive
volume.

### Objective 2: What factors improve player engagement and retention?

**Business Question:** Which factors are associated with higher player
engagement and customer retention?

**Q1: Which platforms have the highest active players?**

```sql
SELECT 
    platform,
    SUM(estimated_active_players) AS total_active_players,
    SUM(peak_concurrent_players) AS total_peak_concurrent,
    SUM(online_players) AS total_online_players,
    SUM(story_mode_players) AS total_story_mode_players,
    SUM(gta_online_players) AS total_gta_online_players
FROM dbo.gta_v_sales
GROUP BY platform
ORDER BY total_active_players DESC;
```

**Observation:** Active player counts follow the same general ranking as
revenue by platform, with GTA Online players consistently outnumbering Story
Mode players across every platform.

**Q2: Does GTA Online increase average playtime?**

```sql
SELECT 
    CASE 
        WHEN (gta_online_players * 1.0 / (gta_online_players + story_mode_players)) >= 0.70 THEN 'High GTA Online Share (70%+)'
        WHEN (gta_online_players * 1.0 / (gta_online_players + story_mode_players)) >= 0.60 THEN 'Moderate GTA Online Share (60-70%)'
        ELSE 'Lower GTA Online Share (<60%)'
    END AS gta_online_share_group,
    COUNT(*) AS transaction_count,
    AVG(average_playtime_hours) AS avg_playtime_hours,
    AVG(average_session_length_minutes) AS avg_session_length
FROM dbo.gta_v_sales
GROUP BY 
    CASE 
        WHEN (gta_online_players * 1.0 / (gta_online_players + story_mode_players)) >= 0.70 THEN 'High GTA Online Share (70%+)'
        WHEN (gta_online_players * 1.0 / (gta_online_players + story_mode_players)) >= 0.60 THEN 'Moderate GTA Online Share (60-70%)'
        ELSE 'Lower GTA Online Share (<60%)'
    END
ORDER BY gta_online_share_group;
```

*Note: An initial version of this query split players into a binary
"GTA Online Players" vs "Non-GTA Online Players" group, but since GTA Online
players outnumber Story Mode players in every single transaction, that split
always returned one empty group. The query was revised to bucket by GTA
Online's share of total players instead, to create meaningful variation.*

**Results:**
| GTA Online Share Group | Transactions | Avg Playtime (hrs) | Avg Session (min) |
|---|---|---|---|
| High (70%+) | 3,939 | 16.36 | 46.36 |
| Moderate (60–70%) | 7,374 | 15.48 | 45.38 |
| Lower (<60%) | 3,467 | 14.62 | 44.25 |

**Observation:** As GTA Online's share of players increases, both average
playtime and session length increase alongside it — confirming GTA Online is
directly associated with deeper player engagement, not just higher player
counts.

**Q3: Which regions have the highest returning customer rates?**

```sql
Select 
    region,
    SUM(returning_customers) AS total_returning_customers,
    SUM(new_customers) AS total_customers,
    (SUM(returning_customers) * 1.0 / (SUM(new_customers + returning_customers))) * 100 AS returning_customer_rate
From dbo.gta_v_sales
Group By region
Order By returning_customer_rate DESC;
```

*Note: An earlier version of this query divided two integer columns
directly, which triggered SQL Server's integer-division truncation and
returned 0 for every region. Fixed by multiplying by `1.0` to force decimal
division.*

**Observation:** Returning customer rate is nearly identical across all
regions (58.4%–58.9%) — a stable, globally consistent metric rather than one
influenced by region.

**Q4: Are returning customers linked to higher DLC or Shark Card revenue?**

```sql
Select 
    CASE 
        WHEN returning_customers > new_customers THEN 'Returning Customers'
        ELSE 'New Customers'
    END AS customer_type,
    SUM(dlc_revenue_usd) AS total_dlc_revenue,
    SUM(shark_card_revenue_usd) AS total_shark_card_revenue
From dbo.gta_v_sales
Group By CASE 
        WHEN returning_customers > new_customers THEN 'Returning Customers'
        ELSE 'New Customers'
    END;
```

**Observation:** Returning customers generate roughly 3x more DLC revenue
and 3x more Shark Card revenue than new customers — one of the strongest
findings in the analysis, showing retention is a major revenue multiplier,
not just a loyalty metric.

**Q5: Does average session length vary by platform or region?**

```sql
Select 
    platform,
    region,
    AVG(average_session_length_minutes) AS avg_session_length
From dbo.gta_v_sales
Group By platform, region
ORDER BY avg_session_length DESC;
```

**Observation:** Platform alone shows little effect on session length, but
region shows a mild, consistent pattern: North America ranks highest (or
near-highest) in session length across nearly every platform, suggesting a
modest regional effect independent of platform choice.

**Q6: Which editions keep players engaged the longest?**

```sql
Select 
    game_edition,
    AVG(average_session_length_minutes) AS avg_session_length,
    AVG(average_playtime_hours) AS avg_playtime_hours
From dbo.gta_v_sales
Group By game_edition
ORDER BY avg_session_length DESC;
```

**Observation:** Session length and playtime are compared across editions to
identify which version of the game retains players' attention longest per
sitting.

**Business Outcome:** Retention is one of the most valuable levers
available — returning players are worth roughly 3x more in ongoing
monetization than new players, and GTA Online engagement directly correlates
with longer play sessions. Retention strategy (loyalty incentives,
returning-player rewards) should be prioritized alongside acquisition.

### Objective 3: How effective are marketing campaigns, promotions, and seasonal events?

**Business Question:** How do marketing campaigns, discounts, holidays, and
special events influence sales and player activity?

**Q1: Which marketing campaigns generated the highest revenue?**

```sql
SELECT 
    marketing_campaign,
    SUM(gross_revenue_usd) AS total_revenue,
    SUM(units_sold) AS total_units_sold,
    SUM(gross_revenue_usd) / SUM(units_sold) AS avg_revenue_per_unit
    From dbo.gta_v_sales
Group By marketing_campaign
Order By total_revenue DESC;
```

**Observation:** Transactions during an active marketing campaign show
meaningfully higher average revenue than those without one — marketing
campaigns show a real, measurable positive impact, unlike discounting.

**Q2: Do holiday seasons significantly increase sales?**

```sql
SELECT 
    CASE 
        WHEN [MONTH] IN (11, 12,1) THEN 'Holiday Season'
        ELSE 'Non-Holiday Season'
    END AS season,
    SUM(gross_revenue_usd) AS total_revenue,
    SUM(units_sold) AS total_units_sold,
    SUM(gross_revenue_usd) / SUM(units_sold) AS avg_revenue_per_unit
From dbo.gta_v_sales
Group By CASE 
        WHEN [MONTH] IN (11, 12,1) THEN 'Holiday Season'
        ELSE 'Non-Holiday Season'
    END;
```

**Observation:** Holiday months (Nov/Dec/Jan) are compared against the rest
of the year to quantify the seasonal revenue lift, consistent with the
monthly spikes already seen in the Python EDA revenue trend.

**Q3: Which major sale events produce the largest spikes?**

```sql
Select 
    major_sale_event,
    SUM(gross_revenue_usd) AS total_revenue,
    SUM(units_sold) AS total_units_sold,
    SUM(gross_revenue_usd) / SUM(units_sold) AS avg_revenue_per_unit
From dbo.gta_v_sales
Group By  major_sale_event
order By total_revenue DESC;
```

**Observation:** Revenue is broken down by named sale event (with `'None'`
representing transactions with no major sale event) to identify which
specific events drive the largest revenue spikes.

**Q4: What discount percentage maximizes revenue?**

```sql
SELECT 
    CASE 
        WHEN discount_percentage = 0 THEN 'No Discount'
        WHEN discount_percentage BETWEEN 0.01 AND 20 THEN '1-20%'
        WHEN discount_percentage BETWEEN 20.01 AND 40 THEN '21-40%'
        WHEN discount_percentage BETWEEN 40.01 AND 60 THEN '41-60%'
        ELSE '60%+'
    END AS discount_bucket,
    SUM(gross_revenue_usd) AS total_revenue,
    SUM(units_sold) AS total_units_sold,
    ROUND(AVG(average_selling_price_usd),2) AS avg_selling_price
FROM dbo.gta_v_sales
GROUP BY CASE 
        WHEN discount_percentage = 0 THEN 'No Discount'
        WHEN discount_percentage BETWEEN 0.01 AND 20 THEN '1-20%'
        WHEN discount_percentage BETWEEN 20.01 AND 40 THEN '21-40%'
        WHEN discount_percentage BETWEEN 40.01 AND 60 THEN '41-60%'
        ELSE '60%+'
    END
ORDER BY discount_bucket ASC;
```

*Note: revised from an initial version that grouped by the raw
`discount_percentage` column, which produced too many small, hard-to-interpret
groups since the column is continuous. Bucketing (consistent with Objective
1, Q5) gives a clearer answer.*

**Observation:** As found in Objective 1, the 41-60% discount range
maximizes both total revenue and units sold, confirming a "sweet spot" rather
than a straight-line relationship between discount size and revenue.

**Q5: Are weekend sales consistently higher than weekday sales?**

```sql
SELECT
    CASE 
        WHEN (weekday_sales_percentage > weekend_sales_percentage) THEN 'Weekday Sales'
        ELSE 'Weekend Sales'
    END AS sales_type,
    SUM(gross_revenue_usd) AS total_revenue
FROM dbo.gta_v_sales
GROUP BY CASE 
        WHEN (weekday_sales_percentage > weekend_sales_percentage) THEN 'Weekday Sales'
        ELSE 'Weekend Sales'
    END;
```

**Observation:** Compares total revenue attributed to periods where weekend
sales share exceeded weekday share, and vice versa, to test whether weekend
sales are a consistent driver.

**Q6: Do special events increase GTA Online player counts?**

```sql
SELECT 
    CASE WHEN major_Sale_Event != 'None' THEN 'Special Event'
         ELSE 'No Special Event'
    END AS event_type,
    SUM(gta_online_players) AS total_gta_online_players,
    SUM(estimated_active_players) AS total_estimated_active_players,
    SUM(peak_concurrent_players) AS total_peak_concurrent_players
FROM dbo.gta_v_sales
GROUP BY CASE WHEN major_Sale_Event != 'None' THEN 'Special Event'
              ELSE 'No Special Event'
         END;
```

**Observation:** Compares GTA Online player activity during special
sale-event periods versus normal periods, to assess whether promotional
events drive incremental online engagement, not just revenue.

**Business Outcome:** Marketing campaigns and moderate discounting (41-60%)
are the most effective, measurable levers for driving revenue — unlike small
or extreme discounts, which show little to no benefit. Holiday season and
major sale events should anchor the primary promotional calendar, with
timing and depth of discount informed directly by these findings.

### Notes & Corrections Made During SQL Analysis

A few issues were caught and corrected during the SQL phase, worth noting as
part of the analytical process:

- **Integer division bug** (Engagement Q3): dividing two integer columns
  directly caused SQL Server to truncate results to 0. Fixed by casting to
  decimal with `* 1.0`.
- **Empty-branch CASE statement** (Engagement Q2): an initial binary split
  (GTA Online vs Non-GTA Online) always returned one group, since GTA Online
  players outnumber Story Mode players in 100% of rows. Replaced with a
  share-based bucketing approach to create meaningful comparison groups.
- **Over-granular grouping** (Marketing Q4): grouping directly by a
  continuous decimal column (`discount_percentage`) produced too many small
  groups to interpret. Replaced with the same bucketing logic used
  successfully in Objective 1.

**Result:** All 18 queries across the three business objectives run
successfully and produce interpretable results. The dataset and SQL layer
are now ready to feed into Tableau for the final dashboard phase.

---

## Tableau Dashboards

Three interactive dashboards were built in Tableau Public, one per business
objective, each combining the corresponding SQL findings into a cohesive
visual story:

**1. Revenue Drivers** — [Live Link](https://public.tableau.com/app/profile/mamon.mhameed/viz/GTAVRevenueDriversDashboard/Dashboard1)
- KPI cards: Total Revenue, Units Sold, Average Selling Price
- Revenue by Country (map), Revenue by Platform, Revenue Trend Over Time
  (with annotations flagging partial years in 2013 and 2026), Digital vs
  Physical Sales, Revenue by Discount Range (highlighting the 41-60%
  "sweet spot")

**2. Engagement & Retention** — [Live Link](https://public.tableau.com/app/profile/mamon.mhameed/viz/GTAVEngagementRetentionDashboard/EngagementRetention)
- KPI cards: Active Players, Returning Customer Rate, Average Playtime
- Active Players by Region, GTA Online vs Story Mode Players, Average
  Playtime by GTA Online Engagement Level, Returning vs New Customer
  Revenue (DLC & Microtransactions), Average Session Length by Platform &
  Region (heatmap)

**3. Marketing & Seasonality Effectiveness** — [Live Link](https://public.tableau.com/app/profile/mamon.mhameed/viz/GTAVMarketingSeasonalityEffectivenessDashboard/MarketingSeasonality)
- KPI cards: Campaign Lift %, Holiday Season Revenue Share, Special Event
  Player Lift
- Campaign vs No Campaign, Revenue by Major Sale Event, Holiday vs
  Non-Holiday Revenue, Weekend vs Weekday Revenue, GTA Online Players:
  Event vs No Event

Each chart carries forward the specific findings and corrections
(bucketing, aliasing, integer-division fixes) established during the SQL
analysis phase, translated into an interactive, filterable visual format.

## Project Summary

This project demonstrates a complete, self-contained data analysis
pipeline: raw CSV → Python cleaning & EDA → SQL Server business-question
querying → Tableau interactive dashboards, with each stage documented,
validated, and corrected where issues were found along the way.
