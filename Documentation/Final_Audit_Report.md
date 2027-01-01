# Final Audit Report – Olist Brazilian E-Commerce Project

**Overall Audit Status:** **PASS WITH ISSUES** (Technically sound, mathematically reconciled, zero fan-out, real refreshable Excel Pivot Tables; minor BI filter and edge-case improvements recommended).

---

## 1. File Inventory & Completeness
All **9 raw CSV files**, **9 cleaned CSV files**, `Data_Quality_Report.xlsx`, `Olist_Master_Dataset.xlsx` (+ CSVs), `Olist_Pivot_Analysis.xlsx`, `README.md`, and `Data_Issues_and_Decisions.md` are present and intact (26 files total). No SQL scripts are present (expected for this Excel/Python pipeline).

## 2. Raw vs Cleaned Data Audit
- **Geolocation:** Raw `1,000,163` rows → Cleaned `738,332` rows (`261,831` exact duplicates removed; 0 remaining).
- **Orders:** `99,441` rows preserved; `0` original timestamps modified; `Date_Validation_Status` added (`Valid`: 95,103 | `Incomplete: Missing Delivery Date`: 2,956 | `Invalid: Carrier < Approved`: 1,350 | `Invalid: Delivered < Carrier`: 23 | `Incomplete + Invalid`: 9).
- **Products:** `32,951` rows preserved; `610` missing categories set to `Unknown`; `2` untranslated categories (`pc_gamer`, `portateis_cozinha_e_preparadores_de_alimentos`) preserved.
- **Customers & Sellers:** All 5-digit ZIP codes preserved as Text (`99,441/99,441` and `3,095/3,095`).
- **Payments & Reviews:** All `103,886` payment rows and `99,224` review rows preserved without dropping multi-payment or multi-review `order_id`s.

## 3. Master Dataset Audit (`Olist_Master_Dataset.xlsx`)
- **Grain:** Order Item (`order_id + order_item_id`) = **112,650 rows** (0 duplicates).
- **Unique Orders:** **98,666** (`Is_First_Item_In_Order` sums to `98,666`, appearing exactly once per order).
- **Calculated Columns:** **0 mismatches** across `Order_Value`, `Purchase_Year`, `Purchase_Month`, `Delivery_Days`, and `Late_Delivery`.

## 4. Payments & Reviews Audit
- **Payments:** `103,886` transactions across `99,440` unique orders totaling **`16,008,872.12`** (100% match across Raw, `Payments_Summary.csv`, and `PT_Payments_by_Type`).
  - **Missing Paid Order:** `bfbd0f9bdef84302105ad712db648a6c` (status: `delivered`, 3 items = `143.46`, 0 payments in raw data).
- **Reviews:** `99,224` rows across `98,673` unique orders; order-level average = **`4.0868`** (`4.09` in `PT_Reviews_Distribution`), with zero item-level duplication.

## 5. Sales & Revenue Reconciliation (`+165,318.88` Difference)
- `SUM(price)` = **`13,591,643.70`**
- `SUM(freight_value)` = **`2,251,909.54`**
- `SUM(Order_Value)` = **`15,843,553.24`** *(Gross Order Item Value, NOT Profit)*
- `SUM(payment_value)` = **`16,008,872.12`**
- **Exact Reconciliation of `16,008,872.12 - 15,843,553.24 = +165,318.88`:**
  1. **`+162,591.95`**: `772` orders with payments but **no order items** (`unavailable`: 603, `canceled`: 161, `created`: 5, `invoiced`: 2, `shipped`: 1).
  2. **`-143.46`**: `1` delivered order (`bfbd0f9bdef84302105ad712db648a6c`) with items but **no payments**.
  3. **`+2,870.98`**: `267` orders with both items and payments differing by `> 0.02` (vouchers/adjustments).
  4. **`-0.59`**: Minor `<= 0.02` cent rounding differences.

## 6. Delivery & Pivot Tables Audit
- **Delivery:** `99,441` orders → `88,649` On-Time (`10.88` days avg), `7,827` Late (`31.52` days avg), `2,965` Not Delivered; overall avg = **`12.56` days**. (`6` canceled orders have a delivery timestamp).
- **Pivot Tables:** All **6** sheets in `Olist_Pivot_Analysis.xlsx` are **real, refreshable Excel PivotTables** sourcing from the correct grain with zero double-counting. **Recommended enhancement:** add `order_status` as a Report Filter (`PageField`) on `PT_Sales_*` and `PT_Delivery_Performance`.
