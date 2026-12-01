# 📊 SalesPulse – AI Powered Smart Sales Analytics System

## 🚀 Overview

SalesPulse is an AI-powered sales analytics application designed to help businesses make data-driven decisions. It analyzes selected historical sales data to generate insights and detect trends.

The system supports dynamic datasets, performs validation, and provides interactive visualizations for better understanding of sales performance across products, regions, and time.

---

## 🎯 Key Features

### 📅 Date-Range Analysis

* Select an analysis start and end date within the uploaded dataset's available date range
* KPIs, charts, insights, customer/business signals, and analysis history recalculate for the selected dates
* Customer/business signals also respond to the selected category, product, and location filters

### 📊 Data Analysis

* Product-wise performance analysis
* Region-wise sales insights
* Seasonal trend detection
* Price vs demand analysis

### 🧠 AI Insights

* Automated insights generation
* Trend detection (growth/decline)
* Best-performing product & region identification

### ⚠️ Data Validation

* Detects:

  * Missing values
  * Invalid entries (negative price/units)
  * Incorrect data formats
* Shows user-friendly error notifications

### 📂 Flexible Data Input

* Upload any CSV/Excel dataset
* Works with dynamic data (no fixed size required)
* Upload directly from the main page instead of searching the sidebar

### 👤 Accounts and Saved Data

* Optional email sign-up and sign-in using Supabase Auth
* Signed-in users can save and reopen datasets in private Supabase Storage
* Analysis history and date-range/scope preferences are saved per account
* Without Supabase credentials, the dashboard remains usable in guest mode and
  keeps its existing local analysis-history behavior
* When Supabase is configured, guest sessions do not read or write shared local
  history; sign in to access account history

---

## 🛠️ Tech Stack

| Category      | Technology Used     |
| ------------- | ------------------- |
| Frontend      | Streamlit           |
| Backend       | Python              |
| Accounts & cloud storage | Supabase Auth, Database, and private Storage |
| Data Handling | Pandas, NumPy       |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | scikit-learn (clustering, elasticity analysis) |

---

## 📁 Dataset Requirements

Only three fields are required for sales analysis:

* **Date** — for example `OrderDate`, `date`, `Sale_Date`, or `transaction_date`
* **Quantity sold** — for example `Order Quantity`, `qty`, `units_sold`, or `amount`
* **Sale price** — for example `Sale Price`, `price`, `Unit Price`, `selling_price`,
  or `Price_INR`

The app detects common column-name variants and does not require `Region`. If both
`City` and `Region` are present, location analysis uses `City`; otherwise it uses
the available region/location field.

Optional columns enrich the analysis:

* **Product and category:** `Product_Name`, `Category`, `Sub_Category`, `Brand`
* **Customer reliability:** `Customer_Satisfaction`, `Rating`, `Reviews_Count`,
  `Return_Rate_Percent`, `Delivery_Days`, `Repeat_Customer`
* **Pricing and profitability:** `Discount_Percent`, `Final_Price_INR`,
  `Competitor_Price_INR`, `Profit_Margin_Percent`
* **Inventory and demand:** `Stock_Available`, `Demand_Level`, `Season`, `Weather`
* **Marketing and shopping funnel:** `Website_Visits`, `Cart_Additions`,
  `Conversion_Rate_Percent`, `Ad_Spend_INR`
* **Customer context:** `Customer_Age`, `Customer_Gender`, `Payment_Method`,
  `City`, `State`, `Region`

Available customer fields are summarized on the dashboard to show customer
satisfaction, reviews, returns, delivery experience, and repeat-customer share.



## 🧪 How to Use

1. Upload your dataset (CSV/XLSX) from the main page
2. Optionally create an account or sign in to save datasets and analysis history
3. Select the analysis start and end dates from within the dataset's date range
4. Optionally filter by category, product, or city/location
5. Explore:

   * Category analysis
   * Price insights
   * AI insights & history
6. Review date-range KPIs, graphs, and insights

## ☁️ Optional Supabase Setup

Supabase Auth handles account creation and sign-in; passwords are not stored by
the app. Cloud accounts, saved datasets, and per-user analysis history require a
Supabase project:

1. Enable the Email provider in Supabase Auth.
2. Run [`supabase_setup.sql`](./supabase_setup.sql) in the Supabase SQL Editor.
   It creates the history/preferences tables, a private dataset bucket, and
   row-level security policies that scope records and files to each account.
3. Add the project URL and **anon/public key** to `.streamlit/secrets.toml`:

   ```toml
   [supabase]
   url = "https://YOUR_PROJECT_ID.supabase.co"
   anon_key = "YOUR_SUPABASE_ANON_KEY"
   ```

   On Streamlit Community Cloud, add the same TOML values in the app's
   **Settings → Secrets**. Environment variables `SUPABASE_URL` and
   `SUPABASE_ANON_KEY` are also supported.
4. Install dependencies with `pip install -r requirements.txt`, then restart
   Streamlit. Users can create accounts from the sidebar; if email confirmation
   is enabled in Supabase, confirm the email before signing in.

Never put a Supabase service-role key in the app or expose it to users. Dataset
files and account history are synced to Supabase only after sign-in. Guest uploads
are analyzed for the current session and are not synced. If Supabase is not
configured, history uses local JSON storage. Existing local history is not
automatically migrated.

---

## ⚠️ Error Handling

The system handles common issues such as:

* `KeyError` (missing columns)
* Invalid dataset format

---

## 📌 Project Objectives

* Help small businesses understand sales patterns
* Enable smarter pricing and inventory decisions
* Provide easy-to-use date-range analytics

---

## 🔮 Future Enhancements

* LSTM/Deep Learning models
* Real-time dashboard integration
* API-based deployment
* Cloud deployment (AWS/GCP)

---

## 👨‍💻 Author

**Piyush Sharma**
BCA Student | Data Science & AI Enthusiast
live demo : https://piyush0s-salespulse-app-gqrl6b.streamlit.app/
---

## 📄 License

This project is for educational and demonstration purposes.

---

## 💡 Final Note

SalesPulse is designed not just as a project, but as a **real-world ready analytics system** capable of handling complex datasets and delivering actionable insights.
