# SalesPulse – University Project Report

> **Evidence status:** This report is based on the source files and the included workbook currently present in the workspace. Items not supported by source code or execution are explicitly marked **Unverified**.

## 1. Title Page

**Project Title:** SalesPulse – Smart Sales Analytics System  
**Student:** Piyush Sharma  
**Programme:** BCA  
**Author information:** README identifies Piyush Sharma as the author.  
**Institution:** Placeholder — add university/college name and enrolment number.  
**Academic year:** Placeholder.

## 2. Certificate Placeholder

[Insert the college certificate signed and stamped by the authorised institution.] This project does not contain a generated certificate.

## 3. Declaration

I declare that this project is submitted for academic evaluation. The implementation, analysis and results should be represented honestly, and any environment or result that has not been executed should be marked as unverified.

**Name:** Piyush Sharma  
**Signature:** __________________  
**Date:** __________________

## 4. Acknowledgement

The student may acknowledge the project guide, department, institution and family. No specific guide or institution information is present in the workspace, so this text must be completed personally.

## 5. Abstract

SalesPulse is a Streamlit-based sales analytics dashboard written in Python. It allows a user to upload a CSV or Excel sales file, validates required date, quantity and price fields, converts supported column-name variants into a common internal schema, and presents date-range-filtered category, product, season, geographic and pricing analysis. It uses Pandas and NumPy for data processing, Plotly for interactive charts, scikit-learn for location clustering and logarithmic price-elasticity regression, and statsmodels for an available ARIMA forecasting module. The application also creates rule-based, data-derived recommendations and saves session summaries to a local JSON history file.

The previously unresolved Git merge markers in app.py have been removed, and the Python source now passes a compile check. A full browser launch and end-to-end test are still **Not verified**. No formal automated test suite or test evidence was found.

## 6. Table of Contents

1. Introduction
2. Problem Statement
3. Objectives
4. Scope
5. Existing System
6. Proposed System
7. Requirements
8. Technologies Used
9. System Architecture
10. Workflow
11. Module Description
12. Features
13. Database and Storage
14. Implementation
15. Testing
16. Results and Screenshots
17. Advantages
18. Limitations
19. Future Scope
20. Conclusion
21. References

## 7. Introduction

Sales records are often stored in spreadsheets and contain many products, locations and periods. Manual review is difficult because totals, trends and relationships must be calculated repeatedly. SalesPulse provides a browser interface that performs these calculations and visualises them interactively.

The project is suitable for a small business analyst or a BCA-level data analytics application. It does not require a separate database server: uploaded data is held in Streamlit session state, and only analysis history is persisted in a JSON file.

## 8. Problem Statement

A business needs to answer questions such as:

- Which category and product generate the most revenue?
- When is demand strongest?
- Which location performs best or needs attention?
- How sensitive are sales to price changes?
- What product or category requires a business action?

Traditional spreadsheet review may be slow, repetitive and inconsistent. The proposed system validates and normalises uploaded sales data, applies common calculations, and returns visual summaries and written recommendations.

## 9. Objectives

- Accept flexible CSV/XLSX sales datasets.
- Detect common date, quantity and price column names.
- Reject invalid or insufficient datasets with understandable messages.
- Filter records by date and optional category, product or area.
- Summarise revenue, units, weekly sales, products and locations.
- Analyse categories, products, seasons and areas.
- Estimate price elasticity and useful price ranges.
- Generate priority-ranked recommendations.
- Store and retrieve short analysis-history sessions.
- Export recommendations as text.

## 10. Scope of Project

### Included

- Desktop-browser dashboard using Streamlit.
- CSV and XLSX upload.
- Dynamic column alias detection.
- Date-range and scope filters.
- Interactive Plotly charts.
- KMeans area clustering.
- Category and product drill-down.
- Customer and commercial signal summaries for optional fields.
- Local JSON history.
- Data-derived recommendations.
- ARIMA helper module for weekly, daily or monthly series.

### Excluded or unverified

- User authentication and role management.
- A relational database or server API.
- Live real-time data ingestion.
- Cloud database storage.
- Production deployment configuration beyond Streamlit/devcontainer files.
- A verified forecasting UI: the merge-conflicted app contains references to forecasting text, but no active ARIMA forecast controls or imports were found in the currently readable app flow.
- Unit/integration tests.

## 11. Existing System

The typical existing approach is to open spreadsheets or BI tools manually, clean column names, create pivot tables, and interpret charts. This may work for small datasets but depends heavily on user expertise and repetitive configuration.

## 12. Proposed System

SalesPulse standardises the data-processing pipeline and presents a common dashboard regardless of compatible source column names. It separates upload/preprocessing, analysis, visualisation, insight generation and history logic into modules.

## 13. Software and Hardware Requirements

### Software

- Python 3.11 is specified in the Dev Container image.
- Streamlit 1.32 or newer.
- Pandas 2.0 or newer.
- NumPy 1.24 or newer.
- statsmodels 0.14 or newer.
- Matplotlib 3.7 or newer.
- Plotly 5.18 or newer.
- scikit-learn 1.3 or newer.
- Microsoft Excel or LibreOffice is optional for creating workbooks.
- A modern browser is required for Streamlit.

### Hardware

No specialised hardware is stated by the project. A standard desktop/laptop with enough memory for Pandas to hold the uploaded dataset is sufficient in principle. The actual performance limit depends on dataset size and KMeans/chart computation.

## 14. Technologies Used

See `03_Technologies_And_Justifications.md` for a detailed technology-by-technology explanation.

## 15. System Architecture

The architecture is a browser-to-Python monolithic Streamlit application. The browser renders Streamlit widgets and charts. app.py controls session state and orchestration. Modules preprocess data and perform independent calculations. Plotly figures are returned to app.py. History is read and written from `outputs/analysis_history.json`.

```mermaid
flowchart LR
    U[User Browser] -->|Upload CSV/XLSX| ST[Streamlit app.py]
    ST --> VAL[Validation and column detection]
    VAL --> PRE[Preprocessing and feature engineering]
    PRE --> DF[Clean Pandas DataFrame in session state]
    DF --> DATERANGE[Date range and scope filters]
    DATERANGE --> KPI[KPI and signal calculations]
    DATERANGE --> CAT[Category analysis]
    DATERANGE --> PROD[Product analysis]
    DATERANGE --> SEAS[Season analysis]
    DATERANGE --> AREA[Area analysis + KMeans]
    DATERANGE --> PRICE[Elasticity + optimal price]
    CAT --> INS[Rule-based insight generator]
    PROD --> INS
    SEAS --> INS
    AREA --> INS
    PRICE --> INS
    INS --> UI[Charts, tables and recommendations]
    DF --> JSON[(outputs/analysis_history.json)]
```

## 16. Project Workflow

1. Streamlit starts app.py and initialises session state.
2. The sidebar accepts a CSV/XLSX file.
3. A temporary file is created for upload processing.
4. The first 50 rows are read for lightweight validation.
5. Required date, quantity and price fields are located by alias mapping.
6. If valid, the full file is loaded and cleaned.
7. Date, quantity, price and derived columns are created.
8. The user selects an analysis date range and optional filters.
9. The filtered DataFrame is sent to analysis modules.
10. KPIs, charts and insights are rendered across six tabs.
11. The session summary is automatically added to local JSON history.
12. The user can review/delete history or download recommendations.

## 17. Module Description

| Module | Responsibility |
|---|---|
| `app.py` | Streamlit UI, session state, upload flow, filters, tab layout and orchestration |
| `modules/preprocessing.py` | Alias detection, validation, cleaning, column engineering and time series helpers |
| `modules/analysis.py` | Season analysis, area clustering and monthly trend |
| `modules/product_analysis.py` | Category and product summaries and charts |
| `modules/price_optimizer.py` | Elasticity, price ranges and price-demand charts |
| `modules/insights.py` | Priority-ranked rule-based recommendations |
| `modules/history_manager.py` | JSON loading, saving, deletion and clearing |
| `salespulse_utils/helpers.py` | Currency/number formatting and optional signal summaries |
| `modules/forecasting.py` | Standalone ARIMA and time-series utility code; not imported by the visible app flow |

## 18. Features and Functionalities

See `04_Features_And_Uniqueness.md`.

## 19. Database Design, if applicable

No relational database is present. The dataset is not inserted into a database. Data exists temporarily as a Pandas DataFrame in Streamlit session state. `outputs/analysis_history.json` is a lightweight persisted JSON store with one summary record per automatically saved analysis session.

## 20. Implementation Details

### Cleaning

The cleaning process maps source headers to standard names. It converts date, quantity and price fields to Pandas types, removes rows with invalid or missing values, removes non-positive quantity/price values, trims and title-cases Product, Area and Category values, and calculates Revenue as quantity × price.

### Season calculation

Month 12 and 1–2 are Winter; 3–5 Summer; 6–9 Monsoon; 10–11 Festive. SalesPerMonth divides season totals by fixed season duration so shorter festive periods are not unfairly penalised.

### Location clustering

Two KMeans clusters are requested when at least two areas exist. Features are standardised with `StandardScaler`, and the cluster with the higher mean revenue is labelled High Performer.

### Price elasticity

A linear regression is fitted to log(price) and log(quantity). The coefficient is reported as elasticity. The implementation requires at least five observations.

### Recommendations

Insights are generated from season, area, elasticity, growth and product calculations. They are not output by an AI model or external AI service.

## 21. Testing and Validation

The source performs format and required-column validation, but no automated test files or test framework configuration were found. The merge-conflict syntax issue is resolved and the source compiles. Actual browser launch and project tests remain **Not verified**.

## 22. Results and Screenshots Placeholder

[Insert screenshots of the landing page, valid upload, KPI cards, category tab, product tab, season tab, area tab, price tab and recommendations tab.] No screenshots or verified run results are included in this source report.

## 23. Advantages

- Flexible uploaded datasets.
- Easy browser interface.
- Interactive visuals.
- Date-range and location/category/product filtering.
- Separation of analysis modules.
- Duration-normalised season comparison.
- Local session history without database setup.
- Downloadable recommendations.

## 24. Limitations

- Merge conflict markers currently prevent app.py parsing.
- No authentication or authorization.
- JSON history is not suitable for concurrent or multi-user production use.
- The data source is uploaded manually; no real-time integration exists.
- Many recommendations contain fixed promotional percentages or advice percentages, while percentages based on data are sometimes clearly calculated.
- ARIMA model selection is basic and forecasting UI is not verified.
- No formal tests or CI workflow are present.
- The project environment has an Application Control policy issue for Pandas DLL loading on the system Python in the analysis environment; this is a local execution issue, not an application architecture result.

## 25. Future Scope

Realistic enhancements include resolving merge conflicts, repairing test and deployment setup, adding user authentication, role-based access, persistent SQL storage, automated tests, file-size limits, API ingestion, forecast UI, model validation, export to PDF/Excel, caching and deployment monitoring.

## 26. Conclusion

SalesPulse demonstrates a practical Python and Streamlit analytics workflow. It combines preprocessing, aggregation, visualisation, clustering, elasticity analysis and recommendation generation in a modular structure. It is suitable as a BCA project at prototype level. Before viva or demonstration, a successful end-to-end browser run must be evidenced.

## 27. References

Add only references the student actually used. Based on package use, university reports may cite official Python, Streamlit, Pandas, NumPy, Plotly, scikit-learn and statsmodels documentation. No external source was researched for this report.
