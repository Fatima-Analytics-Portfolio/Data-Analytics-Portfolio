-- Gold Layer: Product Analytics
-- Enterprise Retail Analytics Platform

-- 1. Product Performance
CREATE OR REPLACE TABLE workspace.retail_gold.gold_product_performance
USING DELTA AS
SELECT
    stock_code AS product_key,
    FIRST(description, TRUE) AS product_description,

    SUM(line_amount) AS gross_sales,

    SUM(quantity) AS units_sold,

    COUNT(DISTINCT invoice) AS invoice_count,

    ROUND(
        SUM(line_amount) / NULLIF(SUM(quantity), 0),
        2
    ) AS average_selling_price

FROM workspace.retail_silver.sales_transactions_classified
WHERE transaction_type = 'NORMAL'
GROUP BY stock_code;


-- 2. Real Product Performance
-- Excludes operational codes and known non-product descriptions
CREATE OR REPLACE TABLE workspace.retail_gold.gold_real_product_performance
USING DELTA AS
SELECT *
FROM workspace.retail_gold.gold_product_performance
WHERE product_key NOT IN ('M', 'DOT', 'POST')
  AND UPPER(TRIM(product_description)) NOT IN (
      'DOTCOM POSTAGE',
      'POSTAGE',
      'ADJUST BAD DEBT',
      'MANUAL'
  )
  AND product_description IS NOT NULL;


-- 3. Product Ranking
CREATE OR REPLACE TABLE workspace.retail_gold.gold_product_ranking
USING DELTA AS
SELECT
    product_key,
    product_description,
    gross_sales,
    units_sold,
    invoice_count,
    average_selling_price,

    RANK() OVER (
        ORDER BY gross_sales DESC
    ) AS revenue_rank

FROM workspace.retail_gold.gold_real_product_performance;


-- 4. Monthly Cancellation Analysis
CREATE OR REPLACE TABLE workspace.retail_gold.gold_cancellation_monthly
USING DELTA AS
WITH monthly_counts AS (
    SELECT
        DATE_TRUNC('MONTH', invoice_date) AS month_start,

        COUNT(DISTINCT CASE
            WHEN transaction_type = 'NORMAL'
            THEN invoice
        END) AS sales_invoices,

        COUNT(DISTINCT CASE
            WHEN transaction_type = 'CANCELLATION'
            THEN invoice
        END) AS cancellation_invoices

    FROM workspace.retail_silver.sales_transactions_classified
    WHERE invoice_date IS NOT NULL
    GROUP BY DATE_TRUNC('MONTH', invoice_date)
)
SELECT
    month_start,
    sales_invoices,
    cancellation_invoices,

    ROUND(
        cancellation_invoices * 100.0
        / NULLIF(sales_invoices + cancellation_invoices, 0),
        2
    ) AS cancellation_rate_pct

FROM monthly_counts;
