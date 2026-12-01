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

---

## 🛠️ Tech Stack

| Category      | Technology Used     |
| ------------- | ------------------- |
| Frontend      | Streamlit           |
| Backend       | Python              |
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

1. Sign in or create an account using Supabase Authentication
2. Upload your dataset (CSV/XLSX)
3. Select the analysis start and end dates from within the dataset's date range
4. Optionally filter by category, product, or city/location
5. Explore:

   * Category analysis
   * Price insights
   * AI insights & history
6. Review date-range KPIs, graphs, and insights

## 🔐 Supabase Authentication Setup

SalesPulse uses Supabase Auth for account creation and sign-in; passwords are
handled by Supabase and are not stored by the app. Create a Supabase project,
enable its Email provider, and copy the project URL and publishable (or legacy
`anon`) key. Add these values to Streamlit secrets:

```toml
[supabase]
url = "https://YOUR_PROJECT_ID.supabase.co"
anon_key = "YOUR_SUPABASE_PUBLISHABLE_OR_ANON_KEY"
```

For local development, save this as `.streamlit/secrets.toml`. For Streamlit
Community Cloud, add the same TOML values in the app's **Settings → Secrets**.
Never use a Supabase `service_role` key in this app or commit real credentials.
If email confirmation is enabled in Supabase, new users must confirm their
address before signing in.

Authentication is hosted by Supabase, but uploaded datasets and analysis history
are not moved to Supabase: analysis history remains in local JSON files, isolated
per signed-in account on the app host. Existing shared history is not migrated
because it cannot be safely assigned to an account.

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
