-- Gold Layer: Customer Analytics and Segmentation
-- Enterprise Retail Analytics Platform

-- 1. Customer Lifetime Analytics
CREATE OR REPLACE TABLE workspace.retail_gold.gold_customer_analytics
USING DELTA AS
SELECT
    customer_id AS customer_key,

    COUNT(DISTINCT invoice) AS total_orders,

    SUM(line_amount) AS lifetime_revenue,

    ROUND(
        SUM(line_amount) / NULLIF(COUNT(DISTINCT invoice), 0),
        2
    ) AS average_order_value,

    MIN(CAST(invoice_date AS DATE)) AS first_purchase_date,

    MAX(CAST(invoice_date AS DATE)) AS last_purchase_date

FROM workspace.retail_silver.sales_transactions_classified
WHERE transaction_type = 'NORMAL'
  AND customer_id IS NOT NULL
GROUP BY customer_id;


-- 2. RFM Analysis
-- Reference date: 2011-12-10
CREATE OR REPLACE TABLE workspace.retail_gold.gold_customer_rfm
USING DELTA AS
WITH customer_metrics AS (
    SELECT
        customer_id AS customer_key,

        DATEDIFF(
            DATE '2011-12-10',
            MAX(CAST(invoice_date AS DATE))
        ) AS recency,

        COUNT(DISTINCT invoice) AS frequency,

        SUM(line_amount) AS monetary

    FROM workspace.retail_silver.sales_transactions_classified
    WHERE transaction_type = 'NORMAL'
      AND customer_id IS NOT NULL
    GROUP BY customer_id
),
rfm_scores AS (
    SELECT
        *,

        NTILE(5) OVER (
            ORDER BY recency DESC
        ) AS r_score,

        NTILE(5) OVER (
            ORDER BY frequency
        ) AS f_score,

        NTILE(5) OVER (
            ORDER BY monetary
        ) AS m_score

    FROM customer_metrics
)
SELECT
    *,

    r_score + f_score + m_score AS rfm_total_score

FROM rfm_scores;


-- 3. Customer Segmentation
CREATE OR REPLACE TABLE workspace.retail_gold.gold_customer_segments
USING DELTA AS
SELECT
    customer_key,
    recency,
    frequency,
    monetary,
    r_score,
    f_score,
    m_score,
    rfm_total_score,

    CASE
        WHEN r_score >= 4 AND f_score >= 4 AND m_score >= 4
            THEN 'Champions'

        WHEN r_score >= 3 AND f_score >= 4
            THEN 'Loyal Customers'

        WHEN r_score <= 2 AND f_score >= 3
            THEN 'At Risk'

        WHEN m_score = 5 AND f_score <= 2
            THEN 'Big Spenders'

        WHEN r_score = 5 AND f_score <= 2
            THEN 'New Customers'

        WHEN r_score <= 2 AND f_score <= 2
            THEN 'Lost Customers'

        ELSE 'Regular Customers'
    END AS customer_segment

FROM workspace.retail_gold.gold_customer_rfm;
