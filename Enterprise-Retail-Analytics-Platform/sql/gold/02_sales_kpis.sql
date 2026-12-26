-- Gold Layer: Sales KPIs
-- Enterprise Retail Analytics Platform

-- 1. Overall Sales KPIs
CREATE OR REPLACE TABLE workspace.retail_gold.gold_sales_kpis
USING DELTA AS
SELECT
    SUM(CASE
        WHEN transaction_type = 'NORMAL'
        THEN line_amount ELSE 0
    END) AS gross_sales,

    SUM(CASE
        WHEN transaction_type = 'CANCELLATION'
        THEN line_amount ELSE 0
    END) AS cancellation_amount,

    SUM(CASE
        WHEN transaction_type IN ('NORMAL', 'CANCELLATION')
        THEN line_amount ELSE 0
    END) AS preliminary_net_sales,

    SUM(CASE
        WHEN transaction_type = 'BAD_DEBT_ADJUSTMENT'
        THEN line_amount ELSE 0
    END) AS bad_debt_adjustments,

    COUNT(DISTINCT CASE
        WHEN transaction_type = 'NORMAL'
        THEN invoice
    END) AS sales_invoices,

    SUM(CASE
        WHEN transaction_type = 'NORMAL'
        THEN quantity ELSE 0
    END) AS units_sold,

    COUNT(CASE
        WHEN transaction_type = 'NORMAL'
        THEN 1
    END) AS sales_lines,

    ROUND(
        SUM(CASE
            WHEN transaction_type = 'NORMAL'
            THEN line_amount ELSE 0
        END)
        /
        NULLIF(COUNT(DISTINCT CASE
            WHEN transaction_type = 'NORMAL'
            THEN invoice
        END), 0),
        2
    ) AS average_order_value

FROM workspace.retail_silver.sales_transactions_classified;


-- 2. Monthly Sales KPIs
CREATE OR REPLACE TABLE workspace.retail_gold.gold_sales_monthly
USING DELTA AS
SELECT
    YEAR(invoice_date) AS sales_year,
    MONTH(invoice_date) AS sales_month,
    DATE_TRUNC('MONTH', invoice_date) AS month_start,

    SUM(CASE
        WHEN transaction_type = 'NORMAL'
        THEN line_amount ELSE 0
    END) AS gross_sales,

    SUM(CASE
        WHEN transaction_type = 'CANCELLATION'
        THEN line_amount ELSE 0
    END) AS cancellation_amount,

    SUM(CASE
        WHEN transaction_type IN ('NORMAL', 'CANCELLATION')
        THEN line_amount ELSE 0
    END) AS preliminary_net_sales,

    COUNT(DISTINCT CASE
        WHEN transaction_type = 'NORMAL'
        THEN invoice
    END) AS sales_invoices

FROM workspace.retail_silver.sales_transactions_classified
WHERE invoice_date IS NOT NULL
GROUP BY
    YEAR(invoice_date),
    MONTH(invoice_date),
    DATE_TRUNC('MONTH', invoice_date);


-- 3. Month-over-Month Growth
CREATE OR REPLACE TABLE workspace.retail_gold.gold_sales_growth
USING DELTA AS
WITH monthly AS (
    SELECT
        month_start,
        gross_sales,
        cancellation_amount,
        preliminary_net_sales,
        sales_invoices
    FROM workspace.retail_gold.gold_sales_monthly
)
SELECT
    month_start,
    gross_sales,
    cancellation_amount,
    preliminary_net_sales,
    sales_invoices,

    LAG(gross_sales) OVER (
        ORDER BY month_start
    ) AS previous_month_sales,

    ROUND(
        (
            gross_sales - LAG(gross_sales) OVER (
                ORDER BY month_start
            )
        )
        /
        NULLIF(LAG(gross_sales) OVER (
            ORDER BY month_start
        ), 0) * 100,
        2
    ) AS mom_growth_pct

FROM monthly;


-- 4. Sales by Country
CREATE OR REPLACE TABLE workspace.retail_gold.gold_sales_by_country
USING DELTA AS
SELECT
    country,
    SUM(CASE
        WHEN transaction_type = 'NORMAL'
        THEN line_amount ELSE 0
    END) AS gross_sales,

    SUM(CASE
        WHEN transaction_type = 'CANCELLATION'
        THEN line_amount ELSE 0
    END) AS cancellation_amount,

    SUM(CASE
        WHEN transaction_type IN ('NORMAL', 'CANCELLATION')
        THEN line_amount ELSE 0
    END) AS preliminary_net_sales,

    COUNT(DISTINCT CASE
        WHEN transaction_type = 'NORMAL'
        THEN invoice
    END) AS sales_invoices

FROM workspace.retail_silver.sales_transactions_classified
GROUP BY country;
