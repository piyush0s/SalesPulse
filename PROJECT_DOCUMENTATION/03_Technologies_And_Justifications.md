# Technologies and Justifications

## 1. Python

**What it is:** A general-purpose programming language.

**Where used:** All application and analytics code.

**Why suitable:** Pandas, scientific packages and Streamlit are Python ecosystems. It enables rapid development for a BCA project.

**Advantages:** Readable syntax, rich analytics libraries, prototyping speed.

**Limitations:** Performance can be lower than compiled languages for very large computations, and memory use can rise with large DataFrames.

**Project contribution:** Provides orchestration and reusable modules.

## 2. Streamlit

**What it is:** A Python framework for creating interactive data applications.

**Where used:** app.py, widgets, tabs, sidebar, KPIs, charts, file uploader and session state.

**Alternative:** Flask/Django with React or HTML/CSS/JavaScript.

**Why selected:** It is faster for an analytics dashboard and requires less frontend/backend setup.

**Advantages:** Rapid UI development, Python-only code, built-in upload/session support.

**Limitations:** Less control over browser behaviour than a custom SPA, rerun model can trigger recomputation, and Cloud session/data persistence is limited.

**Project contribution:** Primary UI and application runtime.

## 3. Pandas

**What it is:** A Python library for tabular data manipulation.

**Where used:** Upload reading, alias mapping, cleaning, grouping, aggregation and time series.

**Alternative:** NumPy-only arrays or a SQL engine.

**Why selected:** Pandas is natural for dynamic spreadsheet/CSV columns and grouped analytics.

**Advantages:** Rich DataFrame operations and Excel/CSV support.

**Limitations:** Large datasets can consume significant memory and operations may be slower than database queries.

**Project contribution:** Core data model and analytics pipeline.

## 4. NumPy

**What it is:** A numerical array and math library.

**Where used:** Numerical operations, price/log calculations and package support for modules.

**Why selected:** Underlying support for Pandas and scikit-learn.

**Advantages:** Efficient numerical computation and vector operations.

**Limitations:** Less convenient than Pandas for labelled mixed-type tables.

**Project contribution:** Numerical calculations and log models.

## 5. Plotly

**What it is:** An interactive data visualisation library.

**Where used:** All interactive charts in the modules and app.

**Alternative:** Matplotlib, Seaborn or Bokeh.

**Why selected:** Plotly integrates with Streamlit and supports hover, zoom and interactive legends.

**Advantages:** Polished browser charts and flexible figure objects.

**Limitations:** Large chart datasets can increase browser memory and page render cost.

**Project contribution:** Usability and visual reporting.

## 6. Matplotlib

**What it is:** A general plotting library.

**Where used:** Declared in requirements, but no direct application import was found in the source.

**Alternative:** Plotly.

**Why declared:** README lists it as part of the intended stack.

**Advantages:** Mature static plotting support.

**Limitations:** Not the active chart library in the inspected code.

**Project contribution:** **Not verified as used at runtime**.

## 7. scikit-learn

**What it is:** A machine-learning library.

**Where used:** `KMeans` for area clustering and `LinearRegression` for log-log price elasticity.

**Alternative:** Manual clustering or statsmodels regression.

**Why selected:** Standard implementation is compact and available in the Python environment.

**Advantages:** Reproducible estimators and feature scaling integration.

**Limitations:** KMeans assumes cluster structure and requires meaningful feature scaling; logarithmic regression can be distorted by data sparsity and correlated variables; no model validation is shown.

**Project contribution:** Adds clustering and quantitative elasticity to rule-based analytics.

## 8. statsmodels

**What it is:** A statistical modelling library.

**Where used:** Standalone `modules/forecasting.py` for stationarity tests and ARIMA.

**Alternative:** sklearn regressors or a simpler moving average.

**Why selected:** Provides explicit ARIMA and ADF stationarity support.

**Advantages:** Statistical summary and confidence intervals.

**Limitations:** Requires enough observations, assumes time-series properties and can be sensitive to sparse or irregular data. Not used by app.py in the visible flow.

**Project contribution:** Prepared forecasting capability, **actual UI use unverified**.

## 9. JSON

**What it is:** A text-based data interchange format.

**Where used:** `outputs/analysis_history.json`.

**Alternative:** SQLite/PostgreSQL/MongoDB.

**Why selected:** Small educational app without database setup.

**Advantages:** Simple, portable and human-readable.

**Limitations:** No relational integrity, query optimisation, concurrent write locking or authentication.

**Project contribution:** Local analysis-history persistence.

## 10. HTML/CSS in Streamlit

**What it is:** Browser markup and styling.

**Where used:** Landing and header text, cards, insight boxes and error cards through `st.markdown(..., unsafe_allow_html=True)`.

**Advantages:** Custom visual appearance within Streamlit.

**Limitations:** Unsafe HTML should be checked carefully when generated content is not fully controlled. The current static CSS is fixed.

**Project contribution:** Custom branding and readability.

## 11. VS Code Dev Container

**What it is:** Reproducible development container configuration.

**Where used:** `.devcontainer/devcontainer.json`.

**Advantages:** Standard Python environment and automatic dependency installation.

**Limitations:** Docker/container support is needed and 8501 must be forwarded.

**Project contribution:** Development setup and Streamlit startup.

## 12. Git

**What it is:** Version-control system.

**Evidence:** Workspace is a Git repository. Merge conflict markers were previously present and have now been resolved in app.py.

**Advantages:** Change tracking and collaboration.

**Limitation in current project:** Unresolved conflicts in app.py indicate merge resolution is incomplete.

## 13. Included Dataset

`data/Flipkart_Sales_Dataset.xlsx` is a real workbook-like dataset in the workspace. Zip/XML inspection found a sheet with 133,504 rows including the header? The XML reported 133504 sheet rows. Header columns begin with OrderDate, OrderID, Delivery Date, CustomerID and continue through Rating. It can be used to demonstrate the app after merge conflicts are resolved. The exact shape and data quality were not executable in Pandas due to local Application Control restrictions; report the count as XML structural evidence only, not a Pandas-verified calculation.

## 14. Technology Not Present

The following should not be claimed without evidence:

- no TensorFlow/PyTorch model;
- no external AI API;
- no REST API;
- no SQL database;
- no user authentication system;
- no Docker image deployment file;
- no CI/CD workflow;
- no automated test framework.

The repository's README does list future enhancements such as LSTM and cloud deployment, but they are recommendations, not implemented features.
