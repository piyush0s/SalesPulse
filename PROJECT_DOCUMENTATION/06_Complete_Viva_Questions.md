# Complete Viva Questions and Answers

> Answers are based on the inspected source. Where evidence is missing, the answer explicitly says unverified or not implemented.

## A. Basic Project Introduction

### 1. What is SalesPulse?
It is a Streamlit-based Python sales analytics dashboard that validates uploaded CSV/XLSX data and presents KPIs, charts and recommendations.

### 2. Why did you choose this title?
SalesPulse refers to a quick health or performance check of sales data, covering revenue, demand, season, product and location.

### 3. Who are the target users?
Small businesses, sales analysts, managers and students may use it to explore sales data interactively.

### 4. Is it web-based or desktop-based?
It is browser-based through a local or hosted Streamlit server.

### 5. What is the main input?
A CSV or XLSX file containing date, quantity and price columns.

### 6. What is the main output?
KPIs, interactive charts, tables, priority-ranked recommendations and a downloadable text report.

### 7. What technologies make up the project?
Python, Streamlit, Pandas, NumPy, Plotly, scikit-learn and statsmodels, with JSON local history.

### 8. Which file starts the application?
app.py.

### 9. How do you run it?
After dependencies are installed: `streamlit run app.py`.

### 10. How does a user begin?
The user uploads a dataset from the sidebar; the data is validated before loading the dashboard.

### 11. What is the purpose of the landing screen?
It asks for a valid dataset and explains required and optional fields.

### 12. Is a fixed database required?
No. The project has no SQL database. It uses a Pandas DataFrame and JSON history.

### 13. Is forecasting implemented in the UI?
An ARIMA module exists, but no active app.py import/use was found in the inspected flow. Therefore UI forecasting is unverified.

### 14. Is this an AI project?
It has automated analytics and rule-based recommendations, but no external generative AI or trained neural model is present.

### 15. What is the included sample dataset?
`data/Flipkart_Sales_Dataset.xlsx`.

## B. Problem Statement and Objectives

### 16. What real-world problem is solved?
Raw sales records are difficult to interpret manually and may not reveal trends, weak locations or pricing sensitivity.

### 17. Why is flexible input useful?
Different organisations use different column names. Alias detection reduces manual formatting.

### 18. What are the project objectives?
Validate uploads, analyse date ranges and dimensions, estimate price effects and generate business actions.

### 19. What is in scope?
CSV/XLSX upload, analytics, charts, recommendations and JSON history.

### 20. What is outside scope?
Authentication, relational database, API integration, real-time ingestion and verified production forecasting.

### 21. Who benefits most?
Small sales teams or analysts who need rapid exploratory analysis.

### 22. What is the expected outcome?
Clear sales summaries and understandable decisions without a spreadsheet-heavy workflow.

### 23. Why is date-range filtering important?
It allows comparison of a selected period and avoids treating unrelated periods as equal.

### 24. Why are optional fields useful?
Customer, marketing, stock and competitor fields make summary signals richer, but are not required for core sales totals.

### 25. What assumption does the project make?
Quantity and price columns represent enough information to calculate units sold and revenue.

## C. Technologies and Tools

### 26. Why is Streamlit used?
It rapidly creates a Python-only interactive browser dashboard.

### 27. Why Pandas?
Pandas provides powerful DataFrame cleaning and grouping operations for CSV/XLSX data.

### 28. Why NumPy?
NumPy provides numerical support used by Pandas and scikit-learn and supports vector math/log calculations.

### 29. Why Plotly instead of static Matplotlib?
Plotly charts support zoom, hover and browser interactions and integrate well with Streamlit.

### 30. Is Matplotlib used in app.py?
No direct import was found. It is listed in requirements and README but is not active in the inspected implementation.

### 31. What is scikit-learn used for?
KMeans clustering and linear regression for elasticity.

### 32. What is KMeans?
An unsupervised method that partitions data points into clusters based on feature similarity.

### 33. What does StandardScaler do?
It scales features to comparable ranges before clustering.

### 34. What is statsmodels used for?
It provides ARIMA and stationarity functions in the forecasting module.

### 35. What database is used?
No relational database. Local history is JSON.

### 36. How are dependencies installed?
Through `pip install -r requirements.txt` or the Dev Container update command.

### 37. What is the Dev Container purpose?
It gives a consistent Python 3.11 environment and launches Streamlit on port 8501.

### 38. What browser is needed?
Any modern browser that can open the Streamlit address.

### 39. Why JSON for history?
It requires less setup for a small single-user prototype.

### 40. What are the disadvantages of JSON history?
Poor concurrency, no relational queries, weak integrity and no built-in role/security features.

## D. Programming and Code Logic

### 41. What is the DataFrame?
A Pandas table with rows of sales records and named columns.

### 42. How are source column names mapped?
`_detect_columns` converts headers to lower-case and matches aliases.

### 43. What internal names does cleaning create?
At minimum: Date, Sales_Quantity, Price, Product, Area and Category.

### 44. How is Revenue calculated?
`Revenue = Sales_Quantity × Price`.

### 45. What happens to invalid quantity/price rows?
They are converted to numeric, missing values are dropped and non-positive quantities/prices are removed.

### 46. How are year and month extracted?
Pandas date properties `.dt.year` and `.dt.month` are used.

### 47. How are seasons assigned?
Month 12 and 1–2 Winter, 3–5 Summer, 6–9 Monsoon, 10–11 Festive.

### 48. What does duration normalisation mean?
Season sales are divided by that season’s fixed number of months.

### 49. Why is it useful?
It reduces bias toward shorter or longer seasons.

### 50. How is category summary produced?
Pandas `groupby("Category")` aggregation calculates revenue, units, average price and order count.

### 51. How is top-N product filtering performed?
Product records are grouped by category/product, sorted by revenue and limited to top-N.

### 52. How is product monthly trend created?
The code uses a monthly Pandas Grouper and sums quantity.

### 53. How is revenue share calculated?
Each category or area total is divided by the overall relevant total and multiplied by 100.

### 54. What is `@st.cache_data` used for?
It caches `run_analyses` results for repeated calls with equivalent inputs.

### 55. What is session state used for?
It stores the cleaned DataFrame, dataset key and last saved history key across reruns.

### 56. What is a temporary file used for?
The uploaded file is copied to a server temporary path so Pandas can read it by filename.

### 57. What is `xyz.py`?
It is an unrelated student console program and is not imported into the dashboard.

## E. Architecture and Workflow

### 58. Explain the complete architecture.
User browser → Streamlit app → validation → cleaning → DataFrame → modules → charts/insights → JSON history.

### 59. Is it MVC?
Not strictly. app.py mixes presentation, session orchestration and some application logic, while modules separate calculations.

### 60. How do modules communicate?
They receive Pandas DataFrames and return DataFrames, figures or dictionaries.

### 61. How does app.py communicate with modules?
It imports functions and calls them directly in the Python process.

### 62. How is output generated?
Pandas aggregates data, modules create Plotly figures or insights, and Streamlit renders them.

### 63. What happens after upload?
The app validates a 50-row sample and cleans the full file if valid.

### 64. What happens on an invalid upload?
Validation errors are displayed and Streamlit stops without loading the dashboard.

### 65. How do filters work?
The date range filters the source DataFrame. Category/product/location controls are used for signal data and filter_label in the visible flow.

### 66. How is the session saved?
After analysis, `save_session` adds a summary record to the JSON store.

### 67. Can multiple users use it?
Not with production-grade isolation. Streamlit session state can separate browser sessions, but history storage is shared local JSON.

## F. Features and Functionalities

### 68. What is the category feature?
It groups revenue and units by category and provides charts and a summary table.

### 69. What is the product feature?
It ranks top products and permits monthly and price-distribution deep dives.

### 70. What is area clustering?
It standardises area features and uses KMeans to classify High and Low Performer zones.

### 71. How many clusters are used?
Two when at least two areas exist.

### 72. What if only one location exists?
The module labels it “Only Zone” instead of clustering.

### 73. What is price elasticity?
It is the coefficient describing how quantity changes in relation to price in a log-log model.

### 74. How should elasticity be interpreted?
Below -1 is elastic, -1 to 0 is inelastic, and positive means a positive observed relationship.

### 75. What is optimal price range?
It is a range based on price points with average sales at or above the 75th percentile.

### 76. What is revenue-optimal price?
The price whose mean row-level `Price × Quantity` is greatest.

### 77. Is it profit optimisation?
No, it does not include cost or true profit margin in the core formula.

### 78. How are recommendations generated?
Multiple rule functions inspect calculated season, area, pricing, growth and product values.

### 79. Can recommendations be exported?
Yes, as plain text.

### 80. What optional customer fields are detected?
Satisfaction, rating, reviews, return rate, delivery days and repeat customer status.

### 81. What optional commercial fields are detected?
Discount, profit margin, conversion, stock, visits, cart additions, ad spend and competitor price.

### 82. What is the history feature?
It shows past session summaries, allows record deletion and clears all sessions.

## G. Database and APIs

### 83. Does the project contain SQL tables?
No.

### 84. What is the JSON record structure?
It contains session ID, timestamp, dataset name, date range, counts, revenue, units, best season, top area and insight metrics/text.

### 85. Does the app CRUD data?
It performs CRUD-like operations on JSON history: create, read, delete and clear. It does not implement CRUD for source sales records.

### 86. Does it call external APIs?
No implementation evidence was found.

### 87. Does it have a REST endpoint?
No separate API endpoints are implemented.

### 88. How is data stored during use?
As a Pandas DataFrame in Streamlit session state.

### 89. Is uploaded data saved permanently?
The source file is temporary; cleaned data is session state; only summary history is written JSON.

### 90. What happens if history JSON is corrupted?
`_load_store` catches the exception and returns an empty list.

## H. Security and Reliability

### 91. Is the project secure?
It has no authentication or encryption, so it cannot be called a secure multi-user system without further work.

### 92. Does it have user login?
No.

### 93. Does it validate input?
Yes, required columns and sample date/numeric fields are validated and cleaning removes invalid rows.

### 94. Does it validate every row?
Cleaning coerces and removes invalid values, but validation is not a strict schema rejection for every later row.

### 95. How does it handle missing values?
Preprocessing drops rows missing Date, quantity or price and optional signal functions ignore or skip missing fields.

### 96. What happens with negative values?
Negative and zero quantity/price rows are removed.

### 97. Is KMeans deterministic?
It uses `random_state=42`, so the result should be reproducible.

### 98. Is elasticity causal?
No. It is an observational relationship that may contain omitted-variable bias.

### 99. Are insights guaranteed to improve profit?
No. They are recommendations requiring business verification.

### 100. How can JSON history fail?
Corruption or concurrent writes can cause data loss or load problems.

### 101. Is CORS disabled in the Dev Container?
Yes, the command disables CORS and XSRF protection flags. This is a configuration choice that should be reviewed for deployment.

### 102. Does HTML injection need consideration?
Because some Markdown uses `unsafe_allow_html=True`, dynamic dataset values and future HTML should be escaped or validated.

### 103. Is file size limited?
No explicit file-size limit was found.

## I. Testing

### 104. How are tests performed?
No formal test suite exists, so testing has not been verified.

### 105. What normal test case would you use?
Valid CSV/XLSX with date, quantity and price plus 10 or more rows.

### 106. What invalid test cases would you use?
Missing required columns, invalid dates/numbers, negative values and fewer than 10 rows.

### 107. What edge cases should be demonstrated?
One location, one category, fewer than five elasticity records and a range with no records.

### 108. What testing tools could be added?
pytest and Streamlit testing helpers.

### 109. Has the app been run end-to-end?
Not verified. The source compile check found merge conflicts.

### 110. How can you prove the app works during viva?
Resolve the conflicts, run the app, show the valid upload and perform a prepared demo, with screenshots or a screen recording as backup.

## J. Limitations and Future Scope

### 111. What are the main limitations?
No database/authentication, no formal tests, merge conflicts, no production API and no verified UI forecasting.

### 112. What future enhancements are realistic?
SQLite/PostgreSQL, authentication, report export, unit tests, API ingestion and forecast UI.

### 113. What is the advantage of SQLite?
It provides local SQL storage with integrity and concurrent-read support better than JSON.

### 114. How could forecasting improve?
Backtesting, baseline models and MAE/RMSE metrics would show whether forecasts are useful.

### 115. How could pricing improve?
Cost and margin data could be added to optimise profit rather than revenue only.

### 116. How could security improve?
User login, role-based access, HTTPS, upload limits and per-user data isolation.

### 117. How could scalability improve?
Cloud database/object storage, worker queues and caching could support larger datasets.

### 118. How could testing improve?
Automated unit/integration tests and CI checks can prevent regressions.

### 119. Why is the project not unique simply because it uses AI?
It uses no external AI model and the ML components are standard methods. Its uniqueness depends on implementation quality and data handling, not the word AI.

### 120. What is the most important next improvement?
Resolve merge conflicts and verify end-to-end startup first.

## K. Challenging Technical Questions

### 121. What happens if a DataFrame has no Category column?
Cleaning creates Category as Product if Product exists; otherwise it creates Category from the fallback Product column.

### 122. What happens if no area exists?
It creates `Area = "Default"` and `Area_Level = "Area"`.

### 123. What happens if City and Region exist?
Column detection chooses City first for the geographic `Area` field.

### 124. How does `pd.Grouper(freq="W")` work?
It creates weekly bins by date and is used for weekly sales series.

### 125. What is season order sorting?
A Pandas ordered categorical is created using Winter, Summer, Monsoon and Festive.

### 126. How does KMeans know which cluster is high performing?
It compares mean `Total_Revenue` of each cluster and labels the greater mean as high performer.

### 127. What if `Total_Revenue` sums to zero in area analysis?
Revenue share division would create division concerns. The current code calculates share directly and should be considered an edge case requiring zero-total protection.

### 128. What is R² in elasticity?
It indicates the proportion of log quantity variation explained by log price in this simple model.

### 129. Why add epsilon 1e-9 before logarithm?
It prevents log zero or log negative-ish edge conditions after cleaning, but negative values should already be removed by preprocessing.

### 130. What does clip(lower=0) do in forecasting?
It removes negative predicted values in the forecast mean and confidence bounds.

### 131. What is ADF stationarity testing?
It checks whether the observed series is stationary; `_auto_diff` differentiates up to twice if needed.

### 132. What is the minimum ARIMA series size?
At least 10 observations, enforced by `fit_and_forecast`.

### 133. What is a confidence interval in forecasting?
A range around each forecast estimate at the 95% level in the statsmodels output, clipped at zero in the code.

### 134. Is the ARIMA order always fixed?
No. Differencing is adjusted; p is 3 if more than 100 observations and 2 otherwise; q is 1 by default.

### 135. What does `st.cache_data` cache?
It caches return values of `run_analyses` for equivalent DataFrame input.

### 136. Why title-case product/category/area values?
It normalises display and grouping for simple inconsistent source casing.

### 137. What bugs can title-casing cause?
Two intentionally different values or acronyms may become the same text.

### 138. What happens if dataset contains duplicate columns?
Pandas may produce duplicate names and alias mapping is not explicitly designed to disambiguate them.

### 139. What happens if the date parser cannot detect mixed formats?
Pandas may fail or infer inconsistently; cleaning should provide clearer per-format validation.

### 140. What is the biggest architectural weakness?
app.py mixes UI and orchestration, while JSON history and the merge conflicts limit production readiness.

## L. Questions if the Examiner Suspects Weak Understanding

### 141. If the app has no database, can it still be called a complete project?
Yes as a prototype if the scope is clearly described. It demonstrates analytics, but multi-user persistence and enterprise requirements need future work.

### 142. Can you explain the difference between ARIMA code and implemented UI?
ARIMA code exists in a module, but app.py is not importing it in the visible flow. I would not claim a forecast demo unless I can show it.

### 143. Why not call it a machine-learning project overall?
It uses KMeans and LinearRegression, but the main output is data aggregation and rule-based recommendations. ML is limited, not the whole system.

### 144. What would you change in this code?
First resolve merge conflicts, then add tests and remove the HTML/JSON issues, then add a database and proper forecasting UI.

### 145. What is your strongest implemented feature?
Dynamic preprocessing plus season and category/location analytics is strongest because it creates a reusable schema and multiple decision views.

### 146. What is the weakest feature?
Local JSON history and lack of authentication/test coverage are the weakest areas.

### 147. What makes the project different from basic charts?
Flexible upload, cleaning, duration-normalised seasons, KMeans, elasticity and generated recommendation text go beyond a simple fixed chart script.

### 148. Is the sample workbook 133,504 rows?
XML structure reported 133,504 sheet rows, but Pandas execution could not verify the final shape due to local Application Control restrictions. It should not be quoted as a verified Pandas result unless the environment is fixed.

### 149. Did you create the workbook yourself?
It is already in the workspace. The project documentation does not claim its authorship or data provenance.

### 150. Can you explain one formula from memory?
Revenue is quantity × price. Revenue share is category/area revenue divided by total revenue × 100.

### 151. Can you explain one insight formula?
The season module divides total season sales by the fixed duration. The highest sales-per-month season is considered peak intensity.

### 152. Can you explain why fixed ad-bonus percentages appear in insights?
They are simple recommendation examples in rule logic, not statistically established percentages.

### 153. Why might price elasticity be unreliable?
Small samples, repeated prices, missing costs, seasonality and omitted variables can bias the relationship.

### 154. How does the app respond to fewer than 10 rows?
It rejects the dataset with a clear validation error.

### 155. How does it respond to no matching date range?
It stops with “No sales records fall within…” before running analyses.

### 156. What evidence exists for testing?
No test files or framework configuration were found. Testing status is unverified.

### 157. What evidence exists for live deployment?
README has a live demo URL, but no deployment manifest or deployment log is in the source. Production status is unverified.

### 158. What evidence exists for security controls?
No authentication or authorization exists, so strong security should not be claimed.

### 159. What would make the project more reliable?
Tests, error logging, database constraints, authentication and controlled data validation.

### 160. What is your final project status honestly?
The project is a well-structured analytics prototype. It has working module-level concepts, but merge conflicts and missing automated verification prevent it from being called launch-ready.
