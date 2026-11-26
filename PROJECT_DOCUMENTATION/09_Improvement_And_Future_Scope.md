# Improvement and Future Scope

## Immediate Fixes

### 1. Verify the End-to-End Launch

The merge conflicts have been resolved and app.py passes compilation. Start Streamlit and verify a complete upload-and-analysis flow before the viva.

### 2. Verify Browser Upload and Analysis

Confirm the valid upload, date filter, charts and history flow in a real browser session. The local environment reported a Pandas DLL/Application Control issue during one system-Python inspection, so use a supported project interpreter and package installation.

### 3. Add Automated Tests

Create unit tests for:

- alias detection;
- required-column validation;
- cleaning of missing/non-positive values;
- season mapping and duration normalisation;
- weekly/daily/monthly grouping;
- elasticity insufficient-data case;
- location clustering single/multiple areas;
- JSON history add/delete/clear;
- date/filter edge cases.

### 4. Add Error Logging

Replace print statements with Python logging and record stack traces only in server logs, not to business users.

### 5. Add File Safeguards

Set maximum upload size, row count and number of columns, and reject unsupported/dangerous files before processing.

## Reliability Improvements

- use SQLite for a single-user local database or PostgreSQL for a deployed multi-user app;
- store schema version and timestamps in history;
- lock or design safe concurrent JSON/SQL writes;
- escape or validate dynamic text used in HTML;
- remove unnecessary CORS/XSRF settings or explain their deployment need;
- cache preprocessing and analysis with stable hashes;
- add loading indicators for large files;
- produce downloadable PDF/Excel reports.

## Security Improvements

- add login and password hashing;
- add role-based access;
- add per-user uploaded datasets and history;
- encrypt secrets and API credentials;
- enforce HTTPS;
- validate upload types and size;
- establish privacy and data-retention policies;
- remove sensitive values from logs.

## Forecasting Improvements

The existing ARIMA module is a foundation. A future implementation should:

- expose daily/weekly/monthly forecasting in the UI;
- compare ARIMA with Naive, Holt-Winters and SARIMA baselines;
- use rolling-origin validation;
- report MAE/RMSE/MAPE;
- support confidence intervals appropriately;
- handle missing and irregular periods;
- avoid claims of accuracy without backtesting;
- allow product/category/location scope.

## Analytics Improvements

- implement cost and margin-aware profit optimisation;
- add A/B-test style experiment planning;
- compare year-over-year growth;
- include discounts and return status in revenue policy;
- add customer segmentation;
- add cohort or repeat-customer analysis;
- add geographic map charts;
- calculate inventory alerts from stock and forecast;
- use confidence/validity flags for small samples;
- standardise multiple currencies.

## Usability Improvements

- add guided data mapping rather than alias-only detection;
- display dropped-row details;
- show missing-column names and available headers;
- offer export to CSV, Excel and PDF;
- add sample demo dataset;
- add reset filters and clear upload actions;
- add a dedicated help page;
- improve mobile layout;
- support dark mode consistently.

## Scalability and Deployment

- move heavy analytics to a worker queue;
- stream or chunk large CSV files;
- store cleaned datasets in object storage;
- use a SQL/warehouse backend;
- add health checks and monitoring;
- add CI/CD;
- run lint and tests in GitHub Actions;
- deploy to a controlled Streamlit or container environment;
- add resource limits and timeout policies.

## Realistic Product Roadmap

### Phase 1

Fix startup, add tests, add upload limits, add SQLite history and improve validation.

### Phase 2

Add login, user roles, report export, cost fields and a verified forecast tab.

### Phase 3

Add API ingestion, scheduled refresh, alerts, multi-user datasets and cloud storage.

### Phase 4

Add more advanced forecasting and customer analytics only after baseline measurements prove the added value.

## Project Expansion Potential

SalesPulse can become a small-business sales management system, an academic retail analytics platform or an embedded BI module. Any of these uses should start with reliable data quality and explicit evaluation, rather than presenting all rules and charts as guaranteed decisions.
