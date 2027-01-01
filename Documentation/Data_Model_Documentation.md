# Olist Power BI – Data Model Architecture (Star Schema)

## 1. Grain & Fact Separation
To prevent **many-to-many fan-out** and **double counting**, tables at different granularities are strictly separated:
- **`Fact_Order_Items` (`Master_Dataset`)**: Grain = One row per **Order Item** (`112,650` rows). Used for Product Sales, Freight, Order Value, Items Sold, Categories, Sellers, and Customer Geography.
- **`Fact_Payments_Summary` (`Payments_Summary`)**: Grain = One row per **Paid Order** (`99,440` rows, `16,008,872.12` total).
- **`Fact_Reviews_Summary` (`Reviews_Summary`)**: Grain = One row per **Reviewed Order** (`98,673` rows, `4.09` avg score).
- **`Dim_Orders` (`olist_orders_dataset`)**: Grain = One row per **Order** (`99,441` rows). Used for Order Status, Date Validation, and Delivery SLA (`Delivery_Days`, `Late_Delivery`).

## 2. Recommended Relationships (Single-Direction Filtering)
| From (Many / Child) | To (One / Parent) | Join Key | Cardinality | Cross-Filter Direction |
|---|---|---|---|---|
| `Fact_Order_Items` | `Dim_Orders` | `order_id` | Many-to-One (`*:1`) | Single (`Dim_Orders` filters `Fact_Order_Items`) |
| `Fact_Order_Items` | `Dim_Products` | `product_id` | Many-to-One (`*:1`) | Single |
| `Fact_Order_Items` | `Dim_Sellers` | `seller_id` | Many-to-One (`*:1`) | Single |
| `Dim_Orders` | `Dim_Customers` | `customer_id` | One-to-One (`1:1`) | Single (`Dim_Customers` filters `Dim_Orders`) |
| `Fact_Payments_Summary` | `Dim_Orders` | `order_id` | One-to-One (`1:1`) | Single (`Dim_Orders` filters `Payments_Summary`) |
| `Fact_Reviews_Summary` | `Dim_Orders` | `order_id` | One-to-One (`1:1`) | Single (`Dim_Orders` filters `Reviews_Summary`) |
| `Dim_Orders` | `Dim_Date` | `Purchase_Date` | Many-to-One (`*:1`) | Single |

## 3. Why This Model Is Safe
- **Zero Fact-to-Fact Joins:** `Fact_Order_Items` never joins directly to `Fact_Payments_Summary` or `Fact_Reviews_Summary`.
- **Consistent Slicing:** Filtering by `Purchase_Year`, `Purchase_Month`, `order_status`, or `customer_state` flows cleanly from `Dim_Date` / `Dim_Customers` -> `Dim_Orders` -> all Fact tables!
- **Note on Category/Seller Slicers:** Product Category (`Dim_Products`) and Seller (`Dim_Sellers`) filter `Fact_Order_Items` only—they do NOT filter `Fact_Payments_Summary` or `Fact_Reviews_Summary` (which are order-level), preventing misleading order-level comparisons.
