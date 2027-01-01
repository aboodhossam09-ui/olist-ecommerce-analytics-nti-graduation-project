# Olist E-Commerce Data Analysis | NTI Graduation Project

## 1. Project Overview
This repository presents an end-to-end data analytics and business intelligence project built on the **Olist Brazilian E-Commerce** dataset. Completed as a collaborative **National Telecommunication Institute (NTI)** graduation project, the workflow covers raw data auditing, data cleaning, relational SQL analysis, fan-out-safe Star Schema data modeling, native Excel Pivot Table reporting, and an interactive 4-page Power BI / Executive BI dashboard.

---

## 2. NTI Graduation Project
This project was developed as the final graduation project for the **Data Analysis Training Program** at the **National Telecommunication Institute (NTI), Egypt**. It demonstrates a structured, production-minded analytics pipeline—from raw multi-table CSV inspection to reconciled executive dashboards—with strict attention to data integrity and zero metric inflation.

---

## 3. Project Objectives
- Audit all 9 relational Olist tables for missing values, duplicates, data types, and chronological anomalies without altering raw source data.
- Clean and standardize records while preserving natural business nulls and multi-item/multi-payment order structures.
- Prevent **Cartesian fan-out and double-counting** across order items, payments, and customer reviews by separating analytical grains.
- Perform independent SQL validation and business querying in SQLite.
- Design a Star Schema semantic model and build a 4-page executive dashboard covering sales, customer intelligence, product/seller performance, and delivery SLA.

---

## 4. Dataset Overview
The Olist Brazilian E-Commerce public dataset spans **9 relational tables**:
- **Orders (`olist_orders_dataset`)**: `99,441` unique orders across all lifecycle statuses.
- **Order Items (`olist_order_items_dataset`)**: `112,650` order-item rows across `98,666` unique orders with items.
- **Order Payments (`olist_order_payments_dataset`)**: `103,886` payment transactions across `99,440` paid orders.
- **Order Reviews (`olist_order_reviews_dataset`)**: `99,224` review records across `98,673` reviewed orders.
- **Products (`olist_products_dataset`)**: `32,951` products with English category translations (`product_category_name_translation`).
- **Customers (`olist_customers_dataset`)**: `99,441` customer-order records across Brazilian states.
- **Sellers (`olist_sellers_dataset`)**: `3,095` marketplace sellers.
- **Geolocation (`olist_geolocation_dataset`)**: `1,000,163` raw rows (`738,332` rows after removing `261,831` exact duplicates).

> *Note: Large raw and intermediate CSV/SQLite database files are excluded from this public repository to keep it lightweight. All SQL queries, Excel audit/pivot workbooks, Power BI project files (`.pbip`), and interactive dashboard deliverables are included.*

---

## 5. Tools and Technologies
- **Microsoft Excel & Power Query**: Data quality auditing, master dataset structuring, and 6 native refreshable Pivot Tables (`Olist_Pivot_Analysis.xlsx`).
- **SQL (SQLite)**: Independent relational database querying, `JOIN`s, aggregations, subqueries, and KPI verification (`Olist_SQL_Analysis.sql`).
- **Power BI (`.pbip`, Power Query M, DAX)**: Star Schema semantic model, single-direction relationships, corporate theme (`Olist_Corporate_Theme.json`), and interactive 4-page Executive BI Dashboard (`Olist_Executive_BI_Dashboard.html`).
- **Python**: Data cleaning, validation scripts, and automated reconciliation checks.

---

## 6. Data Cleaning and Preparation
Key data preparation decisions documented in [Documentation/Data_Issues_and_Decisions.md](Documentation/Data_Issues_and_Decisions.md):
- **Geolocation Deduplication**: Removed `261,831` exact duplicate rows (`1,000,163` → `738,332` rows) while preserving raw data untouched.
- **ZIP Code & ID Preservation**: Enforced `Text` formatting for all IDs and 5-digit `zip_code_prefix` values (`99,441` customers and `3,095` sellers) to prevent leading-zero stripping.
- **Date Validation Flagging**: Instead of deleting or guessing timestamps, added a `Date_Validation_Status` column classifying all `99,441` orders (`Valid`: `95,103`, `Incomplete: Missing Delivery Date`: `2,956`, `Invalid: Carrier < Approved`: `1,350`, `Invalid: Delivered < Carrier`: `23`, `Incomplete + Invalid`: `9`).
- **Product Categories**: Imputed `610` missing category names as `Unknown` and preserved `2` untranslated Portuguese categories (`pc_gamer`, `portateis_cozinha_e_preparadores_de_alimentos`) so `100%` of order items remain linked.
- **Gross Order Value vs. Profit**: Defined `Order_Value = price + freight_value` and explicitly avoided fabricating Profit/Margin since Olist does not include product cost (`COGS`).

---

## 7. Data Quality Validation
All core metrics were cross-validated across **Excel Pivot Tables**, **SQLite SQL queries**, and **Power BI DAX measures** with **100% reconciliation** ([Documentation/Validation_Report.md](Documentation/Validation_Report.md)):

| Metric | Verified Value |
|---|---|
| **Product Sales (`SUM(price)`)** | `13,591,643.70` |
| **Freight Value (`SUM(freight_value)`)** | `2,251,909.54` |
| **Total Order Value (`SUM(price + freight_value)`)** | `15,843,553.24` |
| **Items Sold** | `112,650` |
| **Unique Orders (with items)** | `98,666` |
| **Total Orders (all statuses)** | `99,441` |
| **Total Payments (order level)** | `16,008,872.12` |
| **Average Review Score (order level)** | `4.09` (`4.0868`) |
| **Average Delivery Days (order level)** | `12.56` days |

**Financial Reconciliation (`+165,318.88` Payments vs. Order Value Gap):**
1. `+162,591.95` from `772` orders with payments but no order items (`unavailable`: `603`, `canceled`: `161`, `created`: `5`, `invoiced`: `2`, `shipped`: `1`).
2. `-143.46` from `1` delivered order (`bfbd0f9bdef84302105ad712db648a6c`) with `3` items and no payment record in raw data.
3. `+2,870.98` from `267` orders with material payment-vs-item differences (`> 0.02`, vouchers/adjustments).
4. `-0.59` from `309` minor rounding differences (`<= 0.02`).

---

## 8. Data Analysis Process
1. **Audit & Profiling**: Inspected all 9 raw CSVs and generated `Excel/Data_Quality_Report.xlsx`.
2. **Cleaning & Standardization**: Built cleaned tables and separated order-item grain (`112,650` rows) from order-level `Payments_Summary` (`99,440` rows) and `Reviews_Summary` (`98,673` rows).
3. **SQL Analysis**: Executed independent SQLite queries in `SQL/Olist_SQL_Analysis.sql` and exported results to `SQL/SQL_Analysis_Results.xlsx`.
4. **Pivot & BI Modeling**: Built 6 native Excel Pivot Tables (`Excel/Olist_Pivot_Analysis.xlsx`) and a Power BI Project (`.pbip`) with DAX measures and single-direction Star Schema relationships.

---

## 9. Data Model and Star Schema
To eliminate many-to-many fan-out, tables at different granularities never join directly to each other:
- **Fact Tables**:
  - `Fact_Order_Items` (`112,650` rows — Order Item grain)
  - `Fact_Payments_Summary` (`99,440` rows — Paid Order grain)
  - `Fact_Payments_Detail` (`103,886` rows — Payment Transaction grain)
  - `Fact_Reviews_Summary` (`98,673` rows — Reviewed Order grain)
- **Dimension / Bridge Tables**:
  - `Dim_Orders` (`99,441` rows — Order grain, connected `1:1` / `*:1` with single-direction filtering)
  - `Dim_Customers` (`99,441` rows)
  - `Dim_Products` (`32,951` rows)
  - `Dim_Sellers` (`3,095` rows)
  - `Dim_Date` (Calendar dimension linked via `Purchase_Date`)

Full schema and DAX documentation: [Documentation/Data_Model_Documentation.md](Documentation/Data_Model_Documentation.md) & [Documentation/DAX_Measures.md](Documentation/DAX_Measures.md).

---

## 10. Power BI Dashboard
The Power BI Project (`PowerBI/Olist_Professional_Dashboard.pbip`) and the interactive 4-page Executive BI Dashboard (`PowerBI/Olist_Executive_BI_Dashboard.html`) present four analytical views:

1. **Page 01 — Executive Performance**
   ![Executive Performance](Screenshots/01_Executive_Performance.png)
2. **Page 02 — Sales & Customer Intelligence**
   ![Sales & Customer Intelligence](Screenshots/02_Sales_Customer_Intel.png)
3. **Page 03 — Product & Seller Performance**
   ![Product & Seller Performance](Screenshots/03_Product_Seller_Perf.png)
4. **Page 04 — Delivery & Customer Experience**
   ![Delivery & Experience](Screenshots/04_Delivery_Experience.png)

> *Transparency Note: Microsoft Power BI Desktop `.pbix` is a proprietary binary format that cannot be compiled headlessly without GUI interaction; therefore, the complete Power BI Project (`.pbip` + `.Report` + `.SemanticModel`), Power Query M scripts, DAX measures, corporate theme, and interactive 4-page HTML dashboard are provided.*

---

## 11. Key Business Insights
- **Revenue & Freight Structure**: Total gross order value reached `15.84M` (`13.59M` product sales + `2.25M` freight), with freight representing `14.21%` of total order value across `112,650` items sold and `98,666` unique orders.
- **Delivery SLA Performance**: Out of `99,441` orders, `88,649` were delivered **On-Time** (averaging `10.88` days), `7,827` were **Late** (averaging `31.52` days), and `2,965` were **Not Delivered**—yielding an overall delivery average of `12.56` days.
- **Customer Satisfaction**: Across `98,673` reviewed orders, the order-level average review score is **`4.09` (`4.0868`)**, protected from item-level inflation by modeling reviews at order grain.
- **Data Integrity**: `775` orders in `Dim_Orders` have no line items (primarily `603` unavailable and `164` canceled), and `6` canceled orders carry delivery timestamps in the raw source—both preserved and filterable via `order_status`.

---

## 12. Project Team
This project was completed collaboratively by:
- **Abdelhamid Elsaeidi** — [GitHub](https://github.com/aboodhossam09-ui)
- **Mahmoud El-Basiony** — [LinkedIn](https://www.linkedin.com/in/محمود-البسيونى-a9453b401/)
- **Fares Mohamed** — [LinkedIn](https://www.linkedin.com/in/fares-mohamed-6408a5337)

---

## 13. Repository Structure
```text
olist-ecommerce-analytics-nti-graduation-project/
├── README.md
├── .gitignore
├── Excel/
│   ├── Data_Quality_Report.xlsx
│   ├── Deep_Validation_Results.xlsx
│   ├── Final_Audit_Report.xlsx
│   └── Olist_Pivot_Analysis.xlsx
├── SQL/
│   ├── Olist_SQL_Analysis.sql
│   └── SQL_Analysis_Results.xlsx
├── PowerBI/
│   ├── Olist_Professional_Dashboard.pbip
│   ├── Olist_Professional_Dashboard.Report/
│   ├── Olist_Professional_Dashboard.SemanticModel/
│   ├── Olist_Executive_BI_Dashboard.html
│   ├── Olist_Corporate_Theme.json
│   ├── PowerQuery_M_Scripts.pq
│   └── Dashboard_Previews/
├── Documentation/
│   ├── Data_Issues_and_Decisions.md
│   ├── Data_Model_Documentation.md
│   ├── DAX_Measures.md
│   ├── Final_Audit_Report.md
│   ├── PowerBI_Technical_Documentation.md
│   └── Validation_Report.md
├── Screenshots/
└── Project_Showcase/
```

---

## 14. How to Explore the Project
1. **Interactive Dashboard**: Download and open `PowerBI/Olist_Executive_BI_Dashboard.html` in any modern web browser to explore all 4 interactive pages and KPIs.
2. **Power BI Project**: Open `PowerBI/Olist_Professional_Dashboard.pbip` in **Power BI Desktop** (point data source paths to your local Olist cleaned CSVs).
3. **Excel Pivot Analysis**: Open `Excel/Olist_Pivot_Analysis.xlsx` to inspect the 6 native refreshable Pivot Tables.
4. **SQL Queries**: Review `SQL/Olist_SQL_Analysis.sql` and `SQL/SQL_Analysis_Results.xlsx` for SQLite-based validation and business queries.
5. **Project Showcase Video**: Watch `Project_Showcase/Olist_Project_Showcase.mp4` for a silent executive walkthrough of the architecture and dashboards.
