# Enterprise Retail Analytics Platform

An end-to-end Retail Data Engineering and Analytics project built with **Databricks, Apache Spark, PySpark, SQL, and Delta Lake**.

## Project Overview

This project demonstrates the development of a retail analytics platform using the Medallion Architecture. It transforms raw retail transaction data into structured analytical datasets and business insights.

The project is developed using the Databricks Free Edition and the public UCI Online Retail II dataset.

## Technology Stack

- Databricks Free Edition
- Apache Spark
- PySpark
- Spark SQL
- Delta Lake
- Medallion Architecture
- Git and GitHub

## Dataset

**Source:** [UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii)

- Approximately 1.07 million transaction rows
- Transaction period: December 2009 – December 2011
- Retail transaction data from a UK-based online retailer

## Architecture

```text
Raw Dataset
     |
     v
Bronze Layer
     |
     v
Silver Layer
     |
     v
Gold Layer
     |
     v
Business Analytics
```

### Bronze Layer
- Raw data ingestion
- Delta table creation
- Source metadata tracking

### Silver Layer
- Data cleaning
- Duplicate removal
- Missing-value handling
- Transaction classification
- Data quality checks

### Gold Layer
- Star schema
- Fact and dimension tables
- Sales KPI tables
- Customer analytics
- Product and country performance

## Business Analytics

Implemented analytical capabilities:

- Gross Sales
- Preliminary Net Sales
- Average Order Value (AOV)
- Monthly Sales Growth
- Cancellation Analysis
- Product Performance
- Country Performance
- Customer Lifetime Revenue
- RFM Customer Segmentation

## Data Engineering

- Delta Lake tables
- Schema evolution with Auto Loader
- Data quarantine demonstration
- MERGE INTO and upsert demonstration
- ETL validation notebook
- Databricks Job scheduling

## Project Structure

```text
Enterprise-Retail-Analytics-Platform/
├── README.md
├── docs/
├── notebooks/
├── sql/
├── data/
├── dashboards/
└── tests/
```

## Current Status

**Version:** 1.0 – Initial Project Release

Implemented:
- Bronze, Silver and Gold data layers
- Data profiling and cleaning
- Analytical data modeling
- Sales and customer KPI calculations
- RFM segmentation
- Initial ETL validation and scheduling

Planned:
- Fully automated end-to-end ETL transformations
- Final Executive Dashboard
- Advanced data quality testing
- Additional performance optimization

## Important Data Notes

This dataset represents a single UK-based online retailer. It does not provide complete information about store locations, inventory, cost of goods sold, or marketing spend.

Therefore, unavailable business metrics are not presented as measured facts.

## License and Attribution

Dataset: UCI Online Retail II  
License: CC BY 4.0

Dataset attribution: Chen, D. (2012). Online Retail II. UCI Machine Learning Repository.

---

**Author:** [Your Name]
