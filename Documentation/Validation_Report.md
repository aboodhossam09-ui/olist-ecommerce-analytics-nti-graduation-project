# Power BI & Executive BI Dashboard – Validation Report

## 1. PBIX Generation Note (Transparency)
Although Microsoft Power BI Desktop (`PBIDesktop.exe`) is installed on this machine, `.pbix` is a proprietary binary format that cannot be generated headlessly via CLI/COM without GUI interaction. Therefore, no fabricated `.pbix` file was claimed. Instead, all **official Power BI Desktop building blocks** (`Olist_Corporate_Theme.json`, `PowerQuery_M_Scripts.pq`, `DAX_Measures_Documentation.md`, `Data_Model_Documentation.md`) AND a **complete, interactive 4-page Executive BI Dashboard** (`Olist_Executive_BI_Dashboard.html` + `Olist_Executive_BI_Report.pdf`) built directly from the validated data are provided.

## 2. Cross-Validation Against Excel Outputs
| Metric | Dashboard / BI Cube Value | Audited Excel Value (`Olist_Pivot_Analysis.xlsx`) | Status |
|---|---|---|---|
| Product Sales (`SUM(price)`) | `13,591,643.70` | `13,591,643.70` | **PASS** |
| Freight Value (`SUM(freight_value)`) | `2,251,909.54` | `2,251,909.54` | **PASS** |
| Total Order Value (`SUM(Order_Value)`) | `15,843,553.24` | `15,843,553.24` | **PASS** |
| Items Sold | `112,650` | `112,650` | **PASS** |
| Unique Orders (`Is_First_Item_In_Order`) | `98,666` | `98,666` | **PASS** |
| Total Payments (Order Level) | `16,008,872.12` | `16,008,872.12` | **PASS** |
| Average Review Score (Order Level) | `4.09` (`4.0868`) | `4.09` (`4.0868`) | **PASS** |
| Average Delivery Days (Order Level) | `12.56` | `12.56` | **PASS** |
| Reconciliation Difference (`165,318.88`) | Preserved & documented | Preserved & documented | **PASS** |
