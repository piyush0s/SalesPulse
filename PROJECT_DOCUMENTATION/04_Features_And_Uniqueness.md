# Features and Uniqueness

## Core Features

### 1. CSV/XLSX upload

**What it does:** Accepts any sales file with at least a recognised date, quantity and price field.

**Internal behavior:** The file is copied to a temporary file, validated on the first 50 rows, then cleaned completely.

**Technology:** Streamlit uploader, Pandas, openpyxl/Excel support available through Pandas dependencies.

**Benefit:** No manual column renaming for common header names.

**Limitation:** Validation reads only the beginning in the first pass and the app must be able to read the complete file in Pandas.

### 2. Flexible column detection

**What it does:** Maps aliases such as `OrderDate`, `Sale_Date`, `Units_Sold`, `Unit Price` and `Price_INR` to standard internal names.

**Internal behavior:** Headers are compared to lower-case aliases in `COLUMN_ALIASES`.

**Benefit:** Makes the dashboard reusable for different datasets.

**Limitation:** Misspelled or business-specific headers are not guaranteed to map correctly.

### 3. Data validation and cleaning

**What it does:** Checks required columns and sample types, minimum row count, missing values and non-positive quantity/price.

**Benefit:** Prevents meaningless calculations and explains rejected uploads.

**Limitation:** Validation does not reject outliers, duplicates or inconsistent currencies because there is no data quality policy.

### 4. Date-range analysis

**What it does:** Restricts KPIs and charts to a date range within the dataset.

**Internal behavior:** A Streamlit date input constrains the minimum and maximum date and filters by `Date.dt.date`.

**Benefit:** Supports period comparison and focused reporting.

**Limitation:** Category/product/location controls are not applied uniformly to all main aggregates in the source, although signal cards use them.

### 5. KPI dashboard

**What it does:** Shows total revenue, units sold, average weekly sales, product count, location/area count and date range.

**Benefit:** Gives a rapid overview.

**Limitation:** Weekly average may be distorted if the dataset has irregular missing periods.

### 6. Category analysis

**What it does:** Reports revenue, units, average price, orders and product count per category.

**Internal behavior:** Pandas grouped aggregation plus Plotly revenue/share, monthly trend, average price and heatmap charts.

**Benefit:** Identifies category-level demand and revenue.

**Limitation:** Categories are title-cased and missing category values receive fallback product/all-products labels.

### 7. Product analysis

**What it does:** Lists top products and supports deep-dive product monthly and price-distribution charts.

**Benefit:** Helps reorder and marketing decisions.

**Limitation:** Product values are title-cased and long names are truncated only for labels; the source data is not externally enriched.

### 8. Seasonality analysis

**What it does:** Uses the Indian calendar, groups months into Winter/Summer/Monsoon/Festive and divides season totals by month duration.

**Benefit:** Fair comparison of short and long seasons.

**Limitation:** Month ranges are fixed; Southern or regional calendars may differ.

### 9. Location analysis and clustering

**What it does:** Aggregates revenue and units by City/Region/Area and clusters locations into High or Low Performer groups.

**Technology:** Pandas and scikit-learn `StandardScaler`/`KMeans`.

**Benefit:** Provides a target and underperformer view.

**Limitation:** KMeans labels are derived from current data, are not explanatory in causality and may change as the dataset changes.

### 10. Price elasticity

**What it does:** Fits a log-log linear relationship between price and quantity.

**Benefit:** Gives a category-level sensitivity estimate.

**Limitation:** No causality claim is valid; it is an observational regression with possible omitted-variable bias.

### 11. Optimal price ranges

**What it does:** Calculates a price range associated with above-Q75 average quantity and a price associated with maximum average revenue.

**Benefit:** Supports pricing experiments.

**Limitation:** It is not a profit maximisation model because margin/cost is optional and is not used in the formula.

### 12. Rule-based recommendations

**What it does:** Builds insights and action statements from season, area, elasticity, growth and products.

**Benefit:** Converts calculations into readable business guidance.

**Limitation:** It is rule-based rather than a trained AI model; fixed percentages and suggestions are not proven optimisation strategies.

### 13. Customer and commercial signals

**What it does:** Summarises satisfaction, rating, review count, return rate, delivery days, repeat customer share, discounts, profit margins, conversions, stock, visits, cart additions, ad spend and competitor prices when present.

**Benefit:** Allows richer reporting without redesigning the UI.

**Limitation:** These fields are mostly averages and share calculations, not multivariable analysis.

### 14. Downloadable recommendations

**What it does:** Downloads recommendations as text with title, detail and action.

**Benefit:** Supports report preparation.

**Limitation:** PDF, Excel and formatted report exports are not implemented.

### 15. Analysis history

**What it does:** Stores session summaries in JSON and allows review, delete and clear.

**Benefit:** Tracks past dashboard runs without a database server.

**Limitation:** Session IDs use timestamp to the second and can collide for rapid saves; the code includes a comment/unique UI key fallback but session_id itself is not guaranteed unique under rapid operations.

## Secondary Features

- Custom Streamlit CSS cards and landing page.
- Sidebar dataset and filter controls.
- Interactive Plotly hover and legend controls.
- Revenue formatting in Indian rupees.
- Short/long number formatting.
- Monthly, category and product deep dives.
- Data-derived session summary cards.
- Priority filtering for recommendations.

## What Makes the Project Distinctive

The project has some useful implementation qualities:

1. **Dynamic schema support:** compatible datasets do not need exactly the same headers.
2. **Duration-normalised season analysis:** long versus short season totals are made more comparable.
3. **Combined analytics:** category, product, location, season and price are shown in one dashboard.
4. **Automatic optional signal detection:** the UI adapts when customer or commercial columns exist.
5. **Explainable recommendations:** rule output can be traced to visible metrics.

These qualities make the project more practical than a basic chart-only dashboard, but they do not establish a unique or patented innovation. The main idea is not uncommon. A standard BI dashboard can offer the same features.

## Honest Comparison to a Basic Project

A basic sales project may only read a fixed CSV, calculate one or two totals and show static charts. SalesPulse:

- accepts flexible headers;
- applies validation;
- separates modules;
- provides multiple analysis angles;
- clusters locations;
- estimates elasticity;
- generates structured recommendations;
- stores session history.

The core limitation is that it is a prototype and should not be described as an AI forecasting platform unless the ARIMA or future model is actually demonstrated.

## Suggested Realistic Differentiators

- Verify and complete an ARIMA forecast UI.
- Add backtesting and confidence interval evaluation.
- Add SQL/SQLite storage.
- Add user accounts and report export.
- Add cost and profit fields to meaningful pricing optimisation.
- Add automated tests and CI.
- Add live API ingestion.
- Add geographic maps if location coordinates are available.
