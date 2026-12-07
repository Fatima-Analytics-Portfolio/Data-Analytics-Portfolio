
WITH sl_messages AS (

    SELECT
        d.deviation_case_id,
        d.created,
        d.modified,
        d.`publish`.`from` AS publish_from,
        d.`publish`.`upto` AS publish_upto,

        variant.header AS message_header,
        variant.details AS message_details,
        variant.language AS message_language,
        variant.scope_alias,

        d.priority.importance_level,
        d.priority.influence_level,
        d.priority.urgency_level,

        d.source_file,
        d.snapshot_ts

    FROM sl_commute.bronze.sl_deviations d

    LATERAL VIEW EXPLODE(d.message_variants)
        exploded AS variant

    WHERE variant.language = 'sv'
),

classified_messages AS (

    SELECT
        m.deviation_case_id,
        m.created,
        m.modified,
        m.publish_from,
        m.publish_upto,
        m.message_header,
        m.message_details,
        m.message_language,
        m.scope_alias,
        m.importance_level,
        m.influence_level,
        m.urgency_level,
        m.source_file,
        m.snapshot_ts,

        COLLECT_SET(k.cause_category) AS cause_categories,
        COLLECT_SET(k.keyword) AS matched_keywords

    FROM sl_messages m

    LEFT JOIN {{ ref('deviation_keywords') }} k
        ON LOWER(
            CONCAT(
                COALESCE(m.message_header, ''),
                ' ',
                COALESCE(m.message_details, '')
            )
        ) LIKE CONCAT('%', LOWER(k.keyword), '%')

    GROUP BY
        m.deviation_case_id,
        m.created,
        m.modified,
        m.publish_from,
        m.publish_upto,
        m.message_header,
        m.message_details,
        m.message_language,
        m.scope_alias,
        m.importance_level,
        m.influence_level,
        m.urgency_level,
        m.source_file,
        m.snapshot_ts
)

SELECT *
FROM classified_messages
