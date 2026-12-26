-- Gold Layer: Dimensions and Fact Table
-- Enterprise Retail Analytics Platform

CREATE SCHEMA IF NOT EXISTS workspace.retail_gold;

-- 1. Product Dimension
CREATE OR REPLACE TABLE workspace.retail_gold.dim_product
USING DELTA AS
SELECT
    stock_code AS product_key,
    FIRST(description, TRUE) AS product_description
FROM workspace.retail_silver.sales_transactions_classified
GROUP BY stock_code;


-- 2. Customer Dimension
CREATE OR REPLACE TABLE workspace.retail_gold.dim_customer
USING DELTA AS
SELECT
    customer_id AS customer_key
FROM workspace.retail_silver.sales_transactions_classified
WHERE customer_id IS NOT NULL
GROUP BY customer_id

UNION ALL

SELECT -1 AS customer_key;


-- 3. Date Dimension
CREATE OR REPLACE TABLE workspace.retail_gold.dim_date
USING DELTA AS
SELECT DISTINCT
    CAST(DATE_FORMAT(invoice_date, 'yyyyMMdd') AS INT) AS date_key,
    CAST(invoice_date AS DATE) AS full_date,
    YEAR(invoice_date) AS year,
    QUARTER(invoice_date) AS quarter,
    MONTH(invoice_date) AS month,
    DATE_FORMAT(invoice_date, 'MMMM') AS month_name,
    WEEKOFYEAR(invoice_date) AS week_of_year,
    DAY(invoice_date) AS day_of_month,
    DAYOFWEEK(invoice_date) AS day_of_week
FROM workspace.retail_silver.sales_transactions_classified
WHERE invoice_date IS NOT NULL;


-- 4. Country Dimension
CREATE OR REPLACE TABLE workspace.retail_gold.dim_country
USING DELTA AS
SELECT
    ROW_NUMBER() OVER (ORDER BY country) AS country_key,
    country
FROM (
    SELECT DISTINCT country
    FROM workspace.retail_silver.sales_transactions_classified
    WHERE country IS NOT NULL
);


-- 5. Invoice Line Fact Table
CREATE OR REPLACE TABLE workspace.retail_gold.fact_invoice_line
USING DELTA AS
SELECT
    ROW_NUMBER() OVER (
        ORDER BY s.invoice, s.stock_code, s.invoice_date
    ) AS invoice_line_key,

    s.invoice,
    s.stock_code AS product_key,

    COALESCE(s.customer_id, -1) AS customer_key,

    d.date_key,
    c.country_key,

    s.quantity,
    s.unit_price,
    s.line_amount,
    s.transaction_type

FROM workspace.retail_silver.sales_transactions_classified s

LEFT JOIN workspace.retail_gold.dim_date d
    ON CAST(s.invoice_date AS DATE) = d.full_date

LEFT JOIN workspace.retail_gold.dim_country c
    ON s.country = c.country;
