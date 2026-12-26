
-- Silver Layer: Retail transaction transformations

-- 1. Create Silver schema
CREATE SCHEMA IF NOT EXISTS workspace.retail_silver;

-- 2. Remove exact duplicate records
CREATE OR REPLACE TABLE workspace.retail_silver.sales_transactions_dedup
USING DELTA
AS
SELECT
    invoice,
    stock_code,
    description,
    quantity,
    invoice_date,
    unit_price,
    customer_id,
    country,
    source_sheet,
    ingestion_timestamp
FROM (
    SELECT *,
        ROW_NUMBER() OVER (
            PARTITION BY
                invoice, stock_code, description, quantity,
                invoice_date, unit_price, customer_id,
                country, source_sheet
            ORDER BY ingestion_timestamp
        ) AS rn
    FROM workspace.retail_bronze.transactions
)
WHERE rn = 1;

-- 3. Recover unambiguous missing product descriptions
CREATE OR REPLACE TABLE workspace.retail_silver.sales_transactions_clean
USING DELTA
AS
WITH product_descriptions AS (
    SELECT
        stock_code,
        FIRST(description, TRUE) AS recovered_description
    FROM workspace.retail_silver.sales_transactions_dedup
    GROUP BY stock_code
    HAVING COUNT(DISTINCT description) = 1
)
SELECT
    s.*,
    COALESCE(s.description, p.recovered_description) AS recovered_description
FROM workspace.retail_silver.sales_transactions_dedup s
LEFT JOIN product_descriptions p
    ON s.stock_code = p.stock_code;

-- 4. Classify transaction types
CREATE OR REPLACE TABLE workspace.retail_silver.sales_transactions_classified
USING DELTA
AS
SELECT
    *,
    CASE
        WHEN UPPER(TRIM(recovered_description)) = 'ADJUST BAD DEBT'
            THEN 'BAD_DEBT_ADJUSTMENT'
        WHEN invoice LIKE 'C%'
            THEN 'CANCELLATION'
        WHEN quantity < 0 AND quantity * unit_price = 0
            THEN 'ZERO_VALUE_NEGATIVE_ADJUSTMENT'
        WHEN quantity < 0 AND quantity * unit_price <> 0
            THEN 'VALUE_NEGATIVE_TRANSACTION'
        ELSE 'NORMAL'
    END AS transaction_type
FROM workspace.retail_silver.sales_transactions_clean;
