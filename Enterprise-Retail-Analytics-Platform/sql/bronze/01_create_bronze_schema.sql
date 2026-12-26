-- Create Bronze schema
CREATE SCHEMA IF NOT EXISTS workspace.retail_bronze;

-- Create volume for raw source files
CREATE VOLUME IF NOT EXISTS workspace.retail_bronze.raw_files;

-- Inspect available Bronze tables
SHOW TABLES IN workspace.retail_bronze;

-- Validate raw transaction count
SELECT COUNT(*) AS bronze_row_count
FROM workspace.retail_bronze.transactions;

-- Validate source sheet distribution
SELECT
    source_sheet,
    COUNT(*) AS row_count
FROM workspace.retail_bronze.transactions
GROUP BY source_sheet
ORDER BY source_sheet;
