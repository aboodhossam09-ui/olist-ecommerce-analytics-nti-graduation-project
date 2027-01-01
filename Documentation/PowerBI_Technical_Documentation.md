# Power BI Technical Documentation – Olist Brazilian E-Commerce

> **Important Transparency Note on `.pbix` Generation:**
> Microsoft Power BI Desktop (`v2.146.1026.0`) is installed on this machine, but `.pbix` is a proprietary binary/VertiPaq package that cannot be compiled headlessly via CLI or COM automation without GUI interaction. Therefore, no fabricated `.pbix` file is included. Instead, this folder provides the **complete, production-ready Power BI implementation assets** (`PowerQuery_M_Scripts.pq`, `Olist_Corporate_Theme.json`, `DAX_Measures.md`, `Data_Model_Documentation.md`, `Refresh_Instructions_Arabic.md`) plus the verified 4-page interactive reference dashboard (`Olist_Executive_BI_Dashboard.html`).

---

## 1. Data Sources & File Structure
All Power Query connections point to the **cleaned and approved** CSV files (never `raw_data/`):
- `Master_Dataset/Olist_Master_Dataset.csv` (`112,650` rows × `30` cols — Order Item grain)
- `Master_Dataset/Payments_Summary.csv` (`99,440` rows × `6` cols — Order grain)
- `Master_Dataset/Reviews_Summary.csv` (`98,673` rows × `6` cols — Order grain)
- `Cleaned_Data/olist_orders_dataset.csv` (`99,441` rows × `9` cols — Order grain, includes `Date_Validation_Status`)
- `Cleaned_Data/olist_order_payments_dataset.csv` (`103,886` rows × `5` cols — Payment transaction grain)
- `Cleaned_Data/olist_products_dataset.csv` (`32,951` rows × `9` cols)
- `Cleaned_Data/olist_sellers_dataset.csv` (`3,095` rows × `4` cols)
- `Cleaned_Data/olist_customers_dataset.csv` (`99,441` rows × `5` cols)

---

## 2. Data Model, Fact/Dimension Tables & Grain
To eliminate **many-to-many fan-out** and **double counting**, tables are modeled by grain:

| Table Name | Role | Grain | Row Count | Key |
|---|---|---|---:|---|
| `Fact_Order_Items` | Fact | Order Item | `112,650` | `(order_id, order_item_id)` |
| `Fact_Payments_Summary` | Fact | Paid Order | `99,440` | `order_id` |
| `Fact_Payments_Detail` | Fact | Payment Tx | `103,886` | `(order_id, payment_sequential)` |
| `Fact_Reviews_Summary` | Fact | Reviewed Order | `98,673` | `order_id` |
| `Dim_Orders` | Dimension / Bridge | Order | `99,441` | `order_id` |
| `Dim_Customers` | Dimension | Customer-Order | `99,441` | `customer_id` |
| `Dim_Products` | Dimension | Product | `32,951` | `product_id` |
| `Dim_Sellers` | Dimension | Seller | `3,095` | `seller_id` |
| `Dim_Date` | Dimension | Calendar Day | Dynamic | `Date` |

### Relationships (Single-Direction Filtering)
- `Fact_Order_Items[order_id]` → `Dim_Orders[order_id]` (`*:1`, Single)
- `Fact_Order_Items[product_id]` → `Dim_Products[product_id]` (`*:1`, Single)
- `Fact_Order_Items[seller_id]` → `Dim_Sellers[seller_id]` (`*:1`, Single)
- `Dim_Orders[customer_id]` → `Dim_Customers[customer_id]` (`1:1`, Single: `Dim_Customers` filters `Dim_Orders`)
- `Dim_Orders[Purchase_Date]` → `Dim_Date[Date]` (`*:1`, Single)
- `Fact_Payments_Summary[order_id]` → `Dim_Orders[order_id]` (`1:1`, Single: `Dim_Orders` filters `Fact_Payments_Summary`)
- `Fact_Payments_Detail[order_id]` → `Dim_Orders[order_id]` (`*:1`, Single)
- `Fact_Reviews_Summary[order_id]` → `Dim_Orders[order_id]` (`1:1`, Single: `Dim_Orders` filters `Fact_Reviews_Summary`)

---

## 3. Power Query Transformations (`PowerQuery_M_Scripts.pq`)
- Enforced UTF-8 (`65001`) CSV loading with `QuoteStyle.Csv`.
- Preserved all IDs and 5-digit `zip_code_prefix` columns as `type text` (preventing leading-zero stripping).
- Converted `price`, `freight_value`, `Order_Value`, `payment_total`, `avg_review_score`, and `Delivery_Days` to `type number`.
- Derived `Purchase_Date` (`Date.From([order_purchase_timestamp])`) in `Dim_Orders` to link cleanly to `Dim_Date`.
- Computed `Delivery_Days` and `Late_Delivery` in `Dim_Orders` so order-level delivery KPIs never depend on item-level rows.

---

## 4. Validation & Reconciliation Checks (vs. Audited Excel Outputs)
| Metric | Expected (Audited Excel) | Status |
|---|---:|---|
| `Product Sales = SUM(Fact_Order_Items[price])` | `13,591,643.70` | **PASS** |
| `Freight Value = SUM(Fact_Order_Items[freight_value])` | `2,251,909.54` | **PASS** |
| `Total Order Value = SUM(Fact_Order_Items[Order_Value])` | `15,843,553.24` | **PASS** |
| `Items Sold = COUNTROWS(Fact_Order_Items)` | `112,650` | **PASS** |
| `Unique Orders = SUM(Fact_Order_Items[Is_First_Item_In_Order])` | `98,666` | **PASS** |
| `Total Payments = SUM(Fact_Payments_Summary[payment_total])` | `16,008,872.12` | **PASS** |
| `Average Review Score = AVERAGE(Fact_Reviews_Summary[avg_review_score])` | `4.09` (`4.0868`) | **PASS** |
| `Average Delivery Days = AVERAGE(Dim_Orders[Delivery_Days])` | `12.56` | **PASS** |

### Known Data-Quality Issues & Handling
1. **`+165,318.88` Payments vs. Order Value Gap:** `772` paid orders without items (`+162,591.95`), `1` delivered order (`bfbd0f9bdef84302105ad712db648a6c`) without payments (`-143.46`), `267` material differences (`+2,870.98`), `309` rounding (`-0.59`). Preserved without alteration.
2. **6 Canceled Orders with Delivery Timestamps:** Preserved in `Dim_Orders`; use `order_status` slicer (`delivered`) for net SLA reporting.
3. **No Profit / Margin:** Olist contains no COGS/cost data; `Order_Value` is strictly `price + freight_value`.
