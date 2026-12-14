# Stockholm Commute Reliability
### End-to-End Data Analytics Project

An end-to-end data analytics project focused on analyzing public transport disruptions in Stockholm using Databricks, dbt, SQL, and Power BI.

## 1. Project Overview

This project explores public transport disruption messages from Stockholm's SL transport network.

The objective is to transform raw disruption messages into structured analytical data, classify disruptions into meaningful categories, validate data quality, and communicate the findings through an interactive Power BI dashboard.

The project follows a Medallion-style data architecture with Bronze, Silver, and Gold layers.

## 2. Business Problem

Public transport disruption messages contain useful information about interruptions to daily commuting. However, raw text messages are not immediately suitable for structured analysis.

This project addresses that challenge by:

- Extracting relevant information from disruption messages.
- Identifying disruption categories using keyword-based classification.
- Transforming raw data into analytical datasets.
- Aggregating results into meaningful KPIs.
- Presenting findings through Power BI.

## 3. Project Objectives

- Analyze public transport disruption messages.
- Extract Swedish-language messages.
- Classify disruptions using keyword-based rules.
- Build structured Silver and Gold data models.
- Implement data quality tests using dbt.
- Develop a Power BI dashboard to communicate key findings.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Databricks | Data storage and processing |
| dbt | Data transformation and testing |
| SQL | Data modeling and analysis |
| Power BI | Data visualization and reporting |
| PowerShell | Project and environment management |

## 5. Data Architecture

The project follows a three-layer data architecture:

```text
SL Transport Data
       |
       v
Databricks Bronze
   Raw Data
       |
       v
dbt Silver
   - Swedish message extraction
   - Message processing
   - Keyword-based classification
       |
       v
dbt Gold
   - Category-level aggregation
   - KPI calculations
   - Analytical summaries
       |
       v
Power BI Dashboard
```

## 6. Data Transformation

### Bronze Layer – Raw Data

Raw SL disruption data is stored in the Databricks Bronze layer.

**Source table:**

`sl_commute.bronze.sl_deviations`

### Silver Layer – Data Preparation

The Silver model prepares and classifies the disruption messages.

Key transformation steps:

- Extracting Swedish-language messages.
- Processing message headers and details.
- Matching message text against a keyword reference seed.
- Assigning disruption cause categories.
- Retaining relevant message and metadata fields.

**dbt model:** `stg_sl_deviations`

**Reference seed:** `deviation_keywords.csv`

### Gold Layer – Analytical Modeling

The Gold model aggregates disruption messages by category to create an analytical dataset for reporting.

Key metrics include:

- Message count per category.
- Total distinct disruption cases.
- Percentage of messages per category.
- Category ranking.

**dbt model:** `gold_deviation_category_summary`

**Databricks relation:**

`sl_commute.silver_gold.gold_deviation_category_summary`

## 7. Data Quality & Testing

Data quality checks were implemented using custom dbt tests to validate the transformed datasets.

The project includes:

- Not-null tests.
- Unique category test.

**Test results: 7 tests passed successfully.**

## 8. Power BI Dashboard

The Power BI dashboard presents the main disruption categories and key performance indicators in an interactive reporting interface.

### Dashboard Preview

![Stockholm Commute Reliability Dashboard](dashboard.png)

### Dashboard Components

- Disruption messages by category.
- Percentage of messages by category.
- Total disruption messages.
- Top disruption category.
- Top disruption category count.
- Key analytical insights.

## 9. Key Findings

The current dataset contains **184 distinct disruption cases**.

The category analysis identifies the following patterns:

| Disruption Category | Message Count | Percentage |
|---|---:|---:|
| Stop change | 104 | 56.52% |
| Roadwork | 97 | 52.72% |
| Delay | 22 | 11.96% |
| Route change | 10 | 5.43% |
| Accessibility | 5 | 2.72% |

### Key Insight

Stop changes and roadwork are the most frequently identified categories in the current dataset.

**Important note:** Categories can overlap because a single disruption message may match multiple keywords. Therefore, category counts and percentages are not mutually exclusive and do not add up to 100%.

## 10. Classification Approach & Limitations

Disruption categories are assigned using keyword-based rules and a reference file (`deviation_keywords.csv`).

This approach provides a transparent and straightforward way to classify text messages. However, keyword-based classification may not capture every context or meaning within a message.

A message may also be assigned to more than one category when it matches multiple keyword rules.

## 11. Future Improvements

Potential improvements include:

- Adding time-based disruption analysis.
- Analyzing disruptions by transport line and stop.
- Incorporating weather data to explore potential relationships with disruptions.
- Expanding the Power BI dashboard with additional filters and visualizations.
- Automating data ingestion and transformation workflows.
- Exploring more advanced text classification techniques.

## 12. Author

Developed as a data analytics portfolio project using Databricks, dbt, SQL, and Power BI.
