# Testing and Reliability

## 1. Existing Testing Evidence

No `test_*.py`, `*_test.py`, `tests/` directory or test configuration was found. The documentation session did not execute the app. The source contains print statements and exception handling but no assertion-based test suite.

## 2. Syntax Validation Result

A compile check of `app.py` and modules produced:

```text
app.py, line 122: SyntaxError: invalid decimal literal
```

All previously observed merge conflict markers in app.py were removed. A Python compile check now passes, but a full browser launch and end-to-end test remain not verified.

## 3. Test Case Table

| Test Case | Input/Scenario | Expected Result | Status/Evidence |
|---|---|---|---|
| Valid CSV upload | CSV containing Date/OrderQuantity/Price aliases and 10+ rows | Dataset loads and dashboard appears | Not verified |
| Valid XLSX upload | Workbook with common aliases and 10+ rows | Workbook loads and cleans successfully | Dataset XML structure inspected; execution not verified |
| Missing date column | Upload with quantity and price only | Clear missing Date error | Implemented in source; not executed |
| Missing quantity column | Upload with date and price only | Clear missing Sales_Quantity error | Implemented in source; not executed |
| Missing price column | Upload with date and quantity only | Clear missing Price error | Implemented in source; not executed |
| Invalid date values | Unparseable first 5 date values | Date cannot be parsed message | Implemented in source; not executed |
| Invalid quantity values | Text in quantity column | Non-numeric quantity message | Implemented in source; not executed |
| Invalid price values | Text in price column | Non-numeric price message | Implemented in source; not executed |
| Fewer than 10 rows | Valid columns with 9 rows | Dataset-too-small error | Implemented in source; not executed |
| Missing/nan quantity or price | Rows contain missing values | Rows dropped during cleaning | Implemented in source; not executed |
| Zero quantity | Quantity = 0 | Row removed | Implemented in source; not executed |
| Negative quantity | Quantity = -5 | Row removed | Implemented in source; not executed |
| Zero price | Price = 0 | Row removed | Implemented in source; not executed |
| Negative price | Price = -100 | Row removed | Implemented in source; not executed |
| Normal date range | Valid start/end selected | Matching rows and KPIs | Not verified |
| Reversed date range | Start after end | Error: start must be before/equal end | Implemented in source; not executed |
| Date range with no rows | Valid range outside selected uploaded data | No sales records message | Implemented in source; not executed |
| Missing Category/Area | Required fields valid, optional fields absent | Category fallback and Default Area are created | Implemented in source; not executed |
| City and Region present | `City` and `Region` headers | City preferred over Region | Implemented in source; not executed |
| One location | Only one Area value | `_cluster_areas` labels “Only Zone” | Implemented in source; not executed |
| Multiple locations | 2+ Area values | 2-cluster KMeans and labels | Implemented in source; not executed |
| Fewer than 5 records for elasticity | Category has 4 records | “Insufficient data” | Implemented in source; not executed |
| Elasticity category | 5+ valid price/quantity pairs | Coefficient, interpretation and R² | Not verified |
| Zero or negative cleaned quantities | Dataset contains invalid values | Invalid rows excluded before model use | Implemented in source; not executed |
| ARIMA short series | 9 observations | Descriptive ValueError | Implemented in source; not executed |
| ARIMA 10+ observations | Daily/weekly series | Forecast and confidence interval | Not verified |
| Unsupported frequency | Forecast frequency “M” | Unsupported frequency error | Implemented in source; not executed |
| Save history | Complete analysis | Session added to JSON | Implemented in source; not executed |
| Repeated identical save | Same dataset and date/filter | last_saved_key should prevent duplicate | Implemented in source; not executed |
| Delete session | Valid session ID | Session removed and page reruns | Implemented in source; not executed |
| Corrupt history JSON | Invalid JSON file | History loads as empty list | Implemented in source; not executed |
| Clear history | Clear All button | Empty JSON store | Implemented in source; not executed |

## 4. Reliability Features Implemented

- required-column validation;
- sample date/numeric validation;
- minimum-row check;
- missing/non-positive row removal;
- temporary-file handling;
- date/start-end validation;
- empty-filter checks;
- ARIMA short-series checks;
- safe JSON load fallback;
- cached analysis function;
- data-derived rather than hardcoded core totals;
- download for recommendations.

## 5. Reliability Gaps

- end-to-end browser launch is not yet verified;
- no automated test suite;
- no exception coverage report;
- no logging framework;
- no request/API retry mechanism because no API exists;
- no database transaction mechanism;
- no file-size limit;
- no upload timeout;
- no duplicate or outlier data policy;
- no currency conversion validation;
- no schema version for JSON history;
- no secure storage if deployed;
- no authentication or role protection;
- no formal performance benchmark;
- no model accuracy/backtest validation;
- no audit trail for analytical assumptions;
- no explicit handling for only one category in some chart code, though some functions handle empty/single cases partly.

## 6. Input Validation

The main required data validation is in `validate_dataframe`. It maps the first-level aliases and examines samples. Cleaning later converts values with `errors="coerce"`, drops missing values and removes non-positive quantity/price.

Potential weakness: validation checks the first 50 uploaded rows, but cleaning is applied to the entire file. A valid first section could hide invalid later sections, although cleaning handles those later rows instead of rejecting the complete dataset.

## 7. Data Integrity

Data integrity is achieved mainly through internal standard column names and positive quantity/price filtering. Revenue is always recalculated as `Sales_Quantity * Price`, not trusted from a Revenue upload column.

No relational constraints exist because no relational database exists. Data can be mutated in session state but source file data is not overwritten.

## 8. Security

No authentication or authorization was found. Upload processing is local to the server process. History JSON is not encrypted. Any deployment should restrict access if uploaded business data is confidential.

The app disables Streamlit CORS and XSRF protections in the devcontainer command. This configuration is not a claim of security; it should be reviewed before public deployment.

HTML is inserted with `unsafe_allow_html=True`, but values in the generated CSS/insights come from dataset text in some places. For a production app, escaping/validation should be checked to prevent injected HTML in titles or history values.

## 9. API Reliability

No external API or HTTP endpoint implementation was found. Therefore API retry, timeout and authentication requirements do not apply to the current code. An external API is only a future or README-listed concept.

## 10. Performance

The app uses in-process Pandas operations and `@st.cache_data` around `run_analyses`, which may improve repeated reruns. Plotly charts and KMeans run in the Python process. No benchmark or stress test is present.

Potential bottlenecks:

- large workbook loading;
- repeated parsing after Streamlit reruns;
- many unique categories/areas/products;
- chart size and browser rendering;
- long or invalid product names;
- KMeans feature scaling;
- JSON history growth.

## 11. Edge Cases

- no category column: product name becomes Category;
- no product column: category or All Products becomes Product;
- no area: Default is created;
- city preferred if City and Region both exist;
- one area: no two-cluster comparison;
- short series: ARIMA helper rejects fewer than 10 points;
- category with fewer than five rows: elasticity is unavailable;
- empty date range: app stops;
- empty optional signal fields: cards are omitted;
- history corrupted: empty store is returned;
- runtime launch: not verified after the merge-conflict fix.

## 12. Recommended Testing Strategy for Viva Demo

Use a small, known dataset with at least 20 rows. Include:

- 3 categories;
- 2–3 products per category;
- 2–3 areas;
- all four Indian seasons;
- positive and negative/zero invalid rows;
- one optional customer field;
- one optional marketing/business field.

Demonstrate:

1. invalid upload and validation message;
2. valid upload and cleaned row counts;
3. date filter narrowing KPI values;
4. category and product charts;
5. season peak/low distinction;
6. area clustering;
7. elasticity result;
8. recommendation priority filtering;
9. history save/delete;
10. recommendation download.

Do not claim a result until the app is launched and values are seen on screen.
