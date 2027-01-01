# DAX Measures – Olist Brazilian E-Commerce Power BI Report

> **Rule:** Never calculate `Profit` or `Profit Margin` (no product cost/COGS data exists). Keep `Product Sales`, `Freight Value`, and `Total Order Value` separate.

## 1. Sales & Order Item Measures (`Fact_Order_Items`)
```dax
Product Sales =
SUM ( Fact_Order_Items[price] )

Freight Value =
SUM ( Fact_Order_Items[freight_value] )

Total Order Value =
SUM ( Fact_Order_Items[Order_Value] )

Items Sold =
COUNTROWS ( Fact_Order_Items )

Unique Orders =
SUM ( Fact_Order_Items[Is_First_Item_In_Order] )

Average Order Value (AOV) =
DIVIDE ( [Total Order Value], [Unique Orders], 0 )

Average Item Price =
AVERAGE ( Fact_Order_Items[price] )

Freight Share % =
DIVIDE ( [Freight Value], [Total Order Value], 0 )

Active Sellers =
DISTINCTCOUNT ( Fact_Order_Items[seller_id] )

Category Sales Share % =
DIVIDE (
    [Product Sales],
    CALCULATE ( [Product Sales], ALL ( Dim_Products ) ),
    0
)
```

## 2. Payments Measures (`Fact_Payments_Summary` & `Fact_Payments_Detail` – Order Level)
```dax
Total Payments =
SUM ( Fact_Payments_Summary[payment_total] )

Paid Orders =
COUNTROWS ( Fact_Payments_Summary )

Payment Transactions =
COUNTROWS ( Fact_Payments_Detail )

Total Payment By Type =
SUM ( Fact_Payments_Detail[payment_value] )
```

## 3. Reviews & Customer Experience Measures (`Fact_Reviews_Summary` – Order Level)
```dax
Reviewed Orders =
COUNTROWS ( Fact_Reviews_Summary )

Average Review Score =
AVERAGE ( Fact_Reviews_Summary[avg_review_score] )

Positive Reviews (4-5) % =
DIVIDE (
    CALCULATE (
        COUNTROWS ( Fact_Reviews_Summary ),
        Fact_Reviews_Summary[Rating_Category] IN { "Excellent (5)", "Good (4)" }
    ),
    [Reviewed Orders],
    0
)
```

## 4. Delivery Performance Measures (`Dim_Orders` – Order Level)
```dax
Total Orders (All Statuses) =
COUNTROWS ( Dim_Orders )

Delivered Orders =
CALCULATE (
    COUNTROWS ( Dim_Orders ),
    Dim_Orders[Late_Delivery] <> "Not Delivered"
)

Late Orders =
CALCULATE (
    COUNTROWS ( Dim_Orders ),
    Dim_Orders[Late_Delivery] = "Late"
)

Late Delivery Rate % =
DIVIDE ( [Late Orders], [Delivered Orders], 0 )

Average Delivery Days =
AVERAGE ( Dim_Orders[Delivery_Days] )
```
