# Presentation and Demo Script

## 1. Two-Minute Introduction

SalesPulse is a Python and Streamlit-based smart sales analytics application. The problem it solves is that raw sales spreadsheets are difficult to interpret manually. A business may need to compare categories, products, locations and seasons, understand price sensitivity and decide where to act.

The application accepts a CSV or Excel file. It validates and cleans required date, quantity and price fields, then detects common alternative column names. After the user chooses an analysis date range and optional scope, it calculates revenue and units, creates interactive charts and generates structured recommendations.

For example, it identifies the strongest and weakest season, groups locations using KMeans, estimates category price elasticity and shows the top products. It also stores session summaries in a local JSON history file and allows recommendations to be downloaded.

The implementation uses Pandas and NumPy for processing, Plotly for charts, scikit-learn for clustering and regression, and Streamlit for the interface. An ARIMA forecasting module exists in the code, but the user interface should be described as containing forecasting helpers only until it is demonstrably active. The merge-conflict issue has been resolved; the project is currently prototype-level and still needs complete browser-level verification.

## 2. Five-Minute Explanation

### Slide 1: Problem

Explain that raw data alone does not show decisions. Managers need answers for product, category, location and timing.

### Slide 2: Solution

Present SalesPulse as a flexible dashboard. State that it accepts any sales file containing recognised date, quantity and price fields.

### Slide 3: Architecture

Show app.py at the top: it controls Streamlit session state and UI. Then explain that preprocessing converts the data to a common schema, and analysis modules return summaries and figures.

### Slide 4: Features

Cover date filtering, category/product analysis, season normalisation, KMeans location clustering, elasticity and recommendations.

### Slide 5: Data Flow

Upload → validation → cleaning → date/filter selection → modules → charts/table/insights → JSON history.

### Slide 6: Limitations

Be honest: no database, authentication or external AI model is implemented; the app is a prototype; the merge-conflict issue is resolved, but full end-to-end launch verification is still pending; forecasting code exists but is not verified in the main UI.

### Slide 7: Outcome

The project supports faster exploratory sales analysis and gives explainable actions rather than only charts.

## 3. Architecture Explanation for Speaking

“SalesPulse uses a Streamlit application as both the interface and server controller. app.py receives an uploaded CSV or Excel file and saves a temporary copy. The preprocessing module detects common headers and converts them into standard columns. The cleaned Pandas DataFrame is stored in Streamlit session state and filtered by date. Modules then group the data and return tables and Plotly figures. The insight module combines the calculated results and creates priority-ranked recommendations. A JSON file stores session summaries. There is no separate REST API or SQL database in the current implementation.”

## 4. Live Demo Script

### Before demo

1. Resolve all merge conflicts in app.py.
2. Start the app with `streamlit run app.py`.
3. Confirm port 8501 opens.
4. Have the included workbook and one small invalid test CSV ready.
5. Do not state a result unless the screen visibly confirms it.

### Step 1: Landing page

Point out upload-only landing state, supported required fields and feature cards.

### Step 2: Invalid upload

Upload a file missing Quantity or Price. Explain that `validate_dataframe` identifies aliases and returns a readable error.

### Step 3: Valid upload

Upload the included workbook or a known test dataset. Explain the cleaned row count and date range.

### Step 4: KPIs

Change the date range. Point out revenue, units, weekly average, products and areas.

### Step 5: Category tab

Open category view. Explain grouped aggregation and revenue share.

### Step 6: Product tab

Change top-N and open the deep dive. Explain product monthly trend and price distribution.

### Step 7: Season tab

Explain season month mapping and duration-normalised intensity.

### Step 8: Area tab

Explain the KMeans clustering and High/Low labels.

### Step 9: Price tab

Explain log-log elasticity and the optimal range. Say that the result is observational, not guaranteed causal pricing advice.

### Step 10: Insights and history

Filter priorities, download recommendations, open history and delete a test session.

### Step 11: Closing

Summarise data flow and the one improvement expected next.

## 5. Closing Statement

“SalesPulse demonstrates how Python, Pandas and Streamlit can convert raw sales data into visual and actionable analytics. The project covers the complete workflow from upload and validation to aggregation, visualisation and recommendation. It is still a prototype: future work should include resolving deployment issues, adding persistent database storage and authentication, writing automated tests and validating forecasts and pricing recommendations with real data.”

## 6. Fifteen Priority Viva Questions

1. What problem does SalesPulse solve?
2. How does the app start?
3. What are the three required fields?
4. How are aliases detected?
5. What happens during preprocessing?
6. Why is Revenue calculated from quantity × price?
7. How does date filtering work?
8. What season mapping is used?
9. Why is season intensity normalised?
10. How does KMeans clustering work here?
11. What does elasticity mean?
12. How are insights generated?
13. Is this really an AI model?
14. How is history stored?
15. What are the project's major limitations?
