# Technical Architecture

## 1. Architectural Style

SalesPulse is a **single-process, monolithic Streamlit web application**. Streamlit runs a Python server and renders an interactive browser page. It is not a separate frontend/backend REST application in the current source. app.py is the orchestration and presentation layer, while files in `modules/` contain analysis logic and helper functions.

## 2. Actual Runtime Components

```mermaid
flowchart TD
    A[User browser] --> B[Streamlit server]
    B --> C[app.py]
    C --> D[Upload temp CSV/XLSX]
    D --> E[validate_dataframe]
    E --> F[load_and_clean]
    F --> G[Pandas DataFrame]
    G --> H[Streamlit session state]
    H --> I[Date/filter selection]
    I --> J[Summary and signal helper]
    I --> K[Season/area analysis]
    I --> L[Product/category analysis]
    I --> M[Elasticity/price analysis]
    K --> N[Insights generator]
    L --> N
    M --> N
    N --> O[Tables and Plotly charts]
    O --> A
    G --> P[JSON history manager]
    P --> Q[outputs/analysis_history.json]
```

## 3. Startup and Execution

The Dev Container is configured to install `requirements.txt` and run:

```bash
streamlit run app.py --server.enableCORS false --server.enableXsrfProtection false
```

The application port is 8501. On every Streamlit rerun, app.py may re-execute. Session state preserves the cleaned DataFrame and dataset key. `run_analyses` is decorated with `@st.cache_data`, so repeated calls with equivalent DataFrames can reuse cached results.

## 4. Upload and Validation Flow

1. `st.file_uploader` accepts CSV, XLSX or XLS names.
2. `_save_temp` copies the upload to a temporary file.
3. The first 50 rows are read for validation.
4. `_detect_columns` normalises headers to lower-case and matches aliases.
5. `validate_dataframe` verifies required date, quantity and price mappings, parses sample values and checks for at least 10 rows.
6. If valid, `load_and_clean` reads the entire file.
7. The clean DataFrame is stored in `st.session_state.df`.

## 5. Preprocessing Pipeline

```text
Source header
  -> lower-case alias lookup
  -> rename to internal names
  -> preferred City/Region/Area field
  -> parse Date, Quantity and Price
  -> remove missing/non-positive rows
  -> trim/title-case dimensions
  -> create Year, Month, Week, Season, Revenue, WeekLabel, Quarter
  -> cleaned DataFrame
```

The cleaned DataFrame is the central in-memory data contract between modules. Important standard columns are:

- `Date`, `Sales_Quantity`, `Price`, `Revenue`
- `Product`, `Category`, `Sub_Category`
- `Area`, `Area_Level`
- `Year`, `Month`, `Week`, `Season`, `Quarter`, `WeekLabel`
- Optional source fields retained or mapped by alias detection

## 6. Date and Scope Filtering

The sidebar date input selects a range constrained by the cleaned dataset's minimum and maximum dates. app.py selects matching rows by `Date.dt.date`. Category, product and area controls further select rows for signal metrics.

Important distinction:

- The main `df` used in visualizations is date-filtered.
- `selected_cat`, `selected_prod` and `selected_area` are mostly used to produce filtered signal cards.
- The main analysis functions receive `df`, not a DataFrame narrowed to category/product/location in the visible code. Thus date filtering changes charts, while category/location controls change signal cards and filter_label rather than replacing `df` for every analysis tab.

This behavior should be mentioned accurately during viva; do not claim every chart is filtered by every sidebar control unless the source demonstrates that.

## 7. Analysis Pipeline

`run_analyses(df)` calls:

- `season_analysis(df)`
- `area_analysis(df, area_label)`
- `compute_elasticity(df, category=category)` for each category
- `optimal_price_range(df, category=category)` for each category
- `generate_insights(...)`

## 8. Season Module

`season_analysis` groups by `Season` and calculates total sales, revenue, average price and order count. It adds fixed season duration and sales/revenue per month. It ranks duration-normalised intensity and creates Plotly bar charts and a category-season heatmap.

## 9. Area Module

`area_analysis` aggregates by `Area`, calculates revenue share and distance from the top area, then calls `_cluster_areas`. The KMeans output has a cluster label. The module returns a horizontal bar chart and category/location stacked/bar chart.

## 10. Product and Category Module

Category summaries calculate totals, average price, order count and product count. Product summaries group category/product and return the top N records. Plotly charts convert these aggregates into donuts, bars, area trends and scatter/box plots.

## 11. Price Module

For each category, `compute_elasticity`:

- filters at least five records;
- takes natural logarithms of price and quantity plus a small epsilon;
- fits `LinearRegression`;
- reports coefficient and R².

`optimal_price_range` selects prices whose average units sold are at or above the 75th percentile of average-sales values. `revenue_optimal_price` selects the price with the maximum mean row revenue.

## 12. Insight Module

`generate_insights` combines:

- seasonal peak/underperformance,
- top and low-performing areas,
- pricing elasticity,
- three-month revenue growth,
- top products and declining products.

The result is an `Insight` dataclass with category, priority, title, detail and action fields, sorted High→Medium→Low.

These recommendations are **deterministic rule-based logic**, not an external generative AI model. Calling them “AI-powered” in the UI is supported mainly as an automated decision-support label, not by a trained generative model.

## 13. History Architecture

`history_manager.py` uses JSON rather than SQL. Session records contain timestamp, dataset name, date range, rows, product/area counts, revenue, units, best season, top area and recommendation metrics/text.

The same process's working directory determines `HISTORY_FILE`:

```text
modules/../outputs/analysis_history.json
```

The file is created if missing. It is plain local storage and has no authentication or multi-user locking.

## 14. Output Generation

The output is generated in three forms:

- interactive Plotly figures;
- formatted Streamlit tables/KPIs/cards;
- downloadable recommendation text.

All revenue and quantity figures are derived from the Pandas DataFrame.

## 15. Deployment Architecture

The Dev Container uses Python 3.11 Bookworm. VS Code extensions are Pylance and Python. Streamlit is run on port 8501 with CORS and XSRF protection flags disabled. Streamlit Community Cloud is referenced in README by the live demo link, but there is no deployment manifest or evidence of CI/CD.

## 16. Error and Recovery Flow

- Missing required columns produce a validation error list.
- Bad date/numeric samples produce field-specific messages.
- Datasets with fewer than 10 rows are rejected.
- Cleaning removes missing or non-positive quantity/price values.
- Empty date/filter results stop with an error message.
- ARIMA helper raises descriptive errors for short series or unsupported frequencies.
- History JSON load failure currently returns an empty list without exposing details.

## 17. Concurrency and Scalability

Streamlit reruns are session-oriented, but there is no database or server-side analytics worker. Scaling depends on Streamlit hosting and memory available to each process. Large Excel uploads can increase load time and memory use. KMeans and repeated chart creation are in-process calculations.

## 18. Mermaid State View

```mermaid
stateDiagram-v2
    [*] --> Landing
    Landing --> Validation: Upload file
    Validation --> Landing: Invalid dataset
    Validation --> Loaded: Cleaned successfully
    Loaded --> Filters: Choose date/scope
    Filters --> Analysis: Run calculations
    Analysis --> Dashboard: Render charts and insights
    Dashboard --> History: Auto-save summary
    History --> Dashboard: View/delete/clear
    Dashboard --> [*]: Close browser
```
