# Code and File Explanation

## Workspace Structure

```text
SalesPulse/
├── app.py
├── xyz.py
├── README.md
├── requirements.txt
├── app_logo.png
├── .devcontainer/devcontainer.json
├── data/Flipkart_Sales_Dataset.xlsx
├── modules/
│   ├── analysis.py
│   ├── forecasting.py
│   ├── history_manager.py
│   ├── insights.py
│   ├── preprocessing.py
│   ├── price_optimizer.py
│   └── product_analysis.py
├── salespulse_utils/helpers.py
└── outputs/analysis_history.json
```

## app.py

app.py is the main application entry. It configures Streamlit, defines CSS, initialises session state, handles uploads and validation, applies date and scope filters, calls analysis functions and displays tabs.

### Important areas

- `st.set_page_config` configures title, icon, layout and sidebar.
- `_save_temp` creates a temporary uploaded file.
- `_show_validation_errors` displays required-column and format guidance.
- `run_analyses` calls season, area, elasticity and insight modules.
- Session state stores `df`, `dataset_name` and `last_saved_key`.
- Tabs separate categories, products, seasons, areas, pricing and recommendations/history.

### Core upload flow

```python
uploaded = st.file_uploader(...)
raw = pd.read_csv(tmp_path, nrows=50)
is_valid, errors = validate_dataframe(raw)
st.session_state.df = load_and_clean(tmp_path)
```

Beginner explanation: first a small sample is checked, then the full file is cleaned only if required fields and basic formats look valid.

### Why merge conflicts matter

The three conflict markers have been resolved. app.py now contains the Smart Sales Analytics interface and passes the Python source compile check.

## modules/preprocessing.py

### `COLUMN_ALIASES`

This dictionary maps many source headers to standard names such as `Date`, `Sales_Quantity`, `Price`, `Product`, `Area` and `Category`.

### `_detect_columns`

It creates a lower-case header map and loops through aliases until it finds a match.

Beginner explanation: “What is the real header for Date?” is answered by looking for orderdate, sale_date or transaction_date.

### `validate_dataframe`

It verifies all required mappings and checks sample date/numeric parsing and a minimum of 10 rows.

### `load_and_clean`

This is the main preprocessing function. It reads CSV or Excel, renames common fields, selects City/Region/Area, converts types, drops invalid rows, creates date dimensions and calculates Revenue.

Important derived columns:

- `Year`, `Month`, `Week`
- `Season`
- `Revenue = Sales_Quantity × Price`
- `WeekLabel`
- `Quarter`

### Series helpers

`get_weekly_series`, `get_daily_series` and `get_monthly_series` group sales to time intervals and forward-fill missing periods in daily/weekly/monthly forms. `extend_series_through` expands a series to a target end date and fills missing periods with zero.

## modules/analysis.py

### `season_analysis`

This groups sales by season and applies `SEASON_DURATION`. The key formula is:

```text
Sales_Per_Month = Total_Sales / Season_Months
```

It also identifies peak and low seasons and creates raw and normalised charts.

### `area_analysis`

It groups data by Area and calculates revenue share and versus-top percentage.

### `_cluster_areas`

It scales four area features and applies KMeans with 2 clusters. The cluster with the greatest mean revenue is labelled High Performer.

Beginner explanation: locations are classified based on similar sales/revenue/order patterns, but cluster labels do not prove why a location performs that way.

### `monthly_trend`

It creates a monthly line chart for categories.

## modules/product_analysis.py

### `category_summary`

Returns category totals, average price, order count and product count.

### Category charts

- revenue share donut;
- units bar;
- monthly area trend;
- average price bar;
- category-season revenue heatmap;
- revenue by area/category.

### `product_summary`

Groups product/category and returns top-N records by revenue.

### Deep-dive charts

- top products horizontal bar;
- revenue versus units bubble;
- monthly product trend;
- category price box plot.

## modules/price_optimizer.py

### `compute_elasticity`

It uses:

```text
X = log(Price)
y = log(Sales_Quantity)
model = LinearRegression().fit(X, y)
elasticity = model coefficient
```

The coefficient explains percentage-like relationship under the log-log model. R² measures fit but is not a causal proof.

### `optimal_price_range`

The model first averages quantity by price, computes Q75 and returns prices whose average quantity is at least Q75.

### `revenue_optimal_price`

It calculates `Price × Quantity` for each row and averages it per price, then finds the price with highest mean revenue.

## modules/insights.py

The `Insight` dataclass has:

- category;
- priority;
- title;
- detail;
- action.

The insight generator has five areas:

1. season;
2. area;
3. pricing;
4. growth;
5. product.

The module ranks results by High, Medium and Low.

Examination answer: “This is explainable rule-based automation, not a trained generative AI model.”

## modules/forecasting.py

This is standalone ARIMA code. It supports horizon calculation, stationarity testing, automatic differencing, ARIMA fitting, confidence intervals and Plotly chart generation.

It does not appear to be imported or called by app.py. It should only be described as a present-but-not-verified forecasting module.

## modules/history_manager.py

It saves summary dictionaries to JSON. Its functions are:

- `_load_store`;
- `_save_store`;
- `save_session`;
- `load_history`;
- `delete_session`;
- `clear_all`;
- `get_session`.

## salespulse_utils/helpers.py

It formats currency and large numbers and summarises optional customer/commercial fields.

## outputs/analysis_history.json

Currently the file exists but is empty or contains no displayed records according to source inspection. It is the JSON history store.

## xyz.py

This file is a separate student-console practice program for adding and listing student names/ages. It is not imported by app.py and is not part of the SalesPulse runtime. It should not be presented as an application module.

## .devcontainer/devcontainer.json

It configures Python 3.11 and VS Code Python/Pylance extensions. It installs requirements and starts Streamlit on port 8501.

## app_logo.png

Used as Streamlit page icon and landing/header logo.

## requirements.txt

Declares Streamlit, Pandas, NumPy, statsmodels, Matplotlib, Plotly and scikit-learn. The exact installed versions may be newer due to minimum constraints.

## README.md

Describes features, required/optional fields, objectives and future enhancements. Some enhancement statements should not be repeated as implementation unless source confirms them.

## Viva Code Walkthrough

A natural order is:

1. app.py upload;
2. preprocessing alias/clean;
3. filtering;
4. run_analyses;
5. season and area modules;
6. price module;
7. insights;
8. history;
9. limitations and merge conflict fix.
