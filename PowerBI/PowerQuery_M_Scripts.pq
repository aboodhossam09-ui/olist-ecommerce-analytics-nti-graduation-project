// ============================================================================
// OLIST BRAZILIAN E-COMMERCE - COMPLETE STAR SCHEMA POWER QUERY (M) SCRIPTS
// Dynamic Parameters: Update pBaseFolder if the project folder moves
// ============================================================================

// Parameter: pBaseFolder = "C:\Users\alzahraa\Downloads\nti2027"

// 1. Fact_Order_Items (Grain: Order Item - 112,650 rows)
let
    Source = Csv.Document(File.Contents(pBaseFolder & "\Master_Dataset\Olist_Master_Dataset.csv"), [Delimiter=",", Columns=30, Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromotedHeaders, {
        {"order_id", type text}, {"order_item_id", Int64.Type}, {"Is_First_Item_In_Order", Int64.Type},
        {"order_status", type text}, {"Date_Validation_Status", type text},
        {"order_purchase_timestamp", type datetime}, {"Purchase_Year", Int64.Type}, {"Purchase_Month", type text},
        {"order_delivered_customer_date", type datetime}, {"order_estimated_delivery_date", type datetime},
        {"Delivery_Days", type number}, {"Late_Delivery", type text},
        {"product_id", type text}, {"product_category_clean", type text},
        {"seller_id", type text}, {"seller_state", type text},
        {"customer_id", type text}, {"customer_unique_id", type text}, {"customer_zip_code_prefix", type text}, {"customer_state", type text},
        {"price", type number}, {"freight_value", type number}, {"Order_Value", type number}
    })
in
    ChangedType;

// 2. Fact_Payments_Summary (Grain: Order - 99,440 rows)
let
    Source = Csv.Document(File.Contents(pBaseFolder & "\Master_Dataset\Payments_Summary.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromotedHeaders, {
        {"order_id", type text}, {"payment_total", type number}, {"payment_count", Int64.Type},
        {"max_installments", Int64.Type}, {"payment_types_used", type text}, {"primary_payment_type", type text}
    })
in
    ChangedType;

// 3. Fact_Payments_Detail (Grain: Payment Transaction - 103,886 rows)
let
    Source = Csv.Document(File.Contents(pBaseFolder & "\Cleaned_Data\olist_order_payments_dataset.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromotedHeaders, {
        {"order_id", type text}, {"payment_sequential", Int64.Type}, {"payment_type", type text},
        {"payment_installments", Int64.Type}, {"payment_value", type number}
    })
in
    ChangedType;

// 4. Fact_Reviews_Summary (Grain: Order - 98,673 rows)
let
    Source = Csv.Document(File.Contents(pBaseFolder & "\Master_Dataset\Reviews_Summary.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromotedHeaders, {
        {"order_id", type text}, {"review_count", Int64.Type}, {"avg_review_score", type number},
        {"has_comment", type text}, {"latest_review_score", Int64.Type}, {"Rating_Category", type text}
    })
in
    ChangedType;

// 5. Dim_Orders (Grain: Order - 99,441 rows)
let
    Source = Csv.Document(File.Contents(pBaseFolder & "\Cleaned_Data\olist_orders_dataset.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromotedHeaders, {
        {"order_id", type text}, {"customer_id", type text}, {"order_status", type text},
        {"order_purchase_timestamp", type datetime}, {"order_approved_at", type datetime},
        {"order_delivered_carrier_date", type datetime}, {"order_delivered_customer_date", type datetime},
        {"order_estimated_delivery_date", type datetime}, {"Date_Validation_Status", type text}
    }),
    AddedPurchaseDate = Table.AddColumn(ChangedType, "Purchase_Date", each Date.From([order_purchase_timestamp]), type date),
    AddedDeliveryDays = Table.AddColumn(AddedPurchaseDate, "Delivery_Days", each if [order_delivered_customer_date] = null then null else Number.Round(Duration.TotalDays([order_delivered_customer_date] - [order_purchase_timestamp]), 2), type number),
    AddedLateDelivery = Table.AddColumn(AddedDeliveryDays, "Late_Delivery", each if [order_delivered_customer_date] = null then "Not Delivered" else if [order_delivered_customer_date] > [order_estimated_delivery_date] then "Late" else "On-Time", type text)
in
    AddedLateDelivery;

// 6. Dim_Customers (Grain: Customer-Order - 99,441 rows)
let
    Source = Csv.Document(File.Contents(pBaseFolder & "\Cleaned_Data\olist_customers_dataset.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromotedHeaders, {
        {"customer_id", type text}, {"customer_unique_id", type text},
        {"customer_zip_code_prefix", type text}, {"customer_city", type text}, {"customer_state", type text}
    })
in
    ChangedType;

// 7. Dim_Products (Grain: Product - 32,951 rows)
let
    Source = Csv.Document(File.Contents(pBaseFolder & "\Cleaned_Data\olist_products_dataset.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromotedHeaders, {
        {"product_id", type text}, {"product_category_name", type text},
        {"product_weight_g", type number}
    })
in
    ChangedType;

// 8. Dim_Sellers (Grain: Seller - 3,095 rows)
let
    Source = Csv.Document(File.Contents(pBaseFolder & "\Cleaned_Data\olist_sellers_dataset.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedType = Table.TransformColumnTypes(PromotedHeaders, {
        {"seller_id", type text}, {"seller_zip_code_prefix", type text},
        {"seller_city", type text}, {"seller_state", type text}
    })
in
    ChangedType;

// 9. Dim_Date (Dynamic Calendar Table)
let
    StartDate = #date(2016, 9, 1),
    EndDate = Date.From(DateTime.LocalNow()),
    DayCount = Duration.Days(EndDate - StartDate) + 1,
    DateList = List.Dates(StartDate, DayCount, #duration(1, 0, 0, 0)),
    TableFromList = Table.FromList(DateList, Splitter.SplitByNothing(), {"Date"}, null, ExtraValues.Error),
    ChangedType = Table.TransformColumnTypes(TableFromList, {{"Date", type date}}),
    AddedYear = Table.AddColumn(ChangedType, "Year", each Date.Year([Date]), Int64.Type),
    AddedMonth = Table.AddColumn(AddedYear, "YearMonth", each Date.ToText([Date], "yyyy-MM"), type text)
in
    AddedMonth;
