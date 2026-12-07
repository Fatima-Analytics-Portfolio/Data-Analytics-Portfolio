
WITH category_counts AS (

    SELECT
        cause_category,
        COUNT(*) AS message_count

    FROM {{ ref('stg_sl_deviations') }}

    LATERAL VIEW EXPLODE(cause_categories) e AS cause_category

    GROUP BY cause_category
),

total_messages AS (

    SELECT COUNT(DISTINCT deviation_case_id) AS total_messages
    FROM {{ ref('stg_sl_deviations') }}
)

SELECT
    c.cause_category,
    c.message_count,
    t.total_messages,

    ROUND(
        100.0 * c.message_count / t.total_messages,
        2
    ) AS percentage_of_messages,

    DENSE_RANK() OVER (
        ORDER BY c.message_count DESC
    ) AS category_rank

FROM category_counts c
CROSS JOIN total_messages t
ORDER BY category_rank
