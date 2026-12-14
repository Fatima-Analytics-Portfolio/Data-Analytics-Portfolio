# Stockholm Commute Reliability



An end-to-end data analytics project focused on analyzing public transport disruptions in Stockholm using Databricks, dbt, SQL, and Power BI.



## Project Overview



This project analyzes public transport disruption messages from Stockholm's SL transport network. The goal is to classify disruption messages into meaningful categories, summarize the results, and present key findings through an interactive Power BI dashboard.



## Project Objectives



- Analyze public transport disruption messages.

- Classify disruptions using keyword-based rules.

- Transform raw data into analytical datasets.

- Apply data quality tests.

- Build a Power BI dashboard to communicate key findings.



## Technology Stack



| Technology | Purpose |

|---|---|

| Databricks | Data storage and processing |

| dbt | Data transformation and testing |

| SQL | Data analysis and modeling |

| Power BI | Dashboard development |

| PowerShell | Project and environment management |



## Data Architecture



The project follows a Bronze, Silver, and Gold data architecture.



```text

SL Transport Data

&#x20;      |

&#x20;      v

Databricks Bronze

&#x20;      |

&#x20;      v

dbt Silver

- Swedish message extraction

- Keyword-based classification

&#x20;      |

&#x20;      v

dbt Gold

- Category-level aggregation

- KPI calculations

&#x20;      |

&#x20;      v

Power BI Dashboard

```



## Data Transformation



### Bronze Layer



Raw SL disruption data is stored in the Databricks Bronze layer.



Source table:



`sl_commute.bronze.sl_deviations`



### Silver Layer



The dbt Silver model:



- Extracts Swedish-language messages.

- Processes message headers and details.

- Matches message text against a keyword reference seed.

- Assigns disruption cause categories.

- Retains relevant message and metadata fields.



Model:



`stg_sl_deviations`



Reference seed:



`deviation_keywords.csv`



### Gold Layer



The Gold model aggregates disruption messages by cause category.



It calculates:



- Message count per category.

- Total distinct disruption cases.

- Percentage of messages per category.

- Category ranking.



Model:



`gold_deviation_category_summary`



Databricks relation:



`sl_commute.silver_gold.gold_deviation_category_summary`



## Data Quality



Custom dbt tests were implemented to validate the transformed datasets.



The project includes:



- Not-null tests.

- Unique category test.



**Test results:** 7 tests passed successfully.



## Power BI Dashboard
### Dashboard Preview

![Stockholm Commute Reliability Dashboard](dashboard.png)


The dashboard presents the main disruption categories and key performance indicators.



Current dashboard components:



- Disruption messages by category.

- Percentage of messages by category.

- Total disruption messages.

- Top disruption category count.

- Top disruption category.

- Key analytical insights.



## Key Findings



Based on the current dataset of 184 distinct disruption cases:



| Category | Message Count | Percentage |

|---|---:|---:|

| Stop change | 104 | 56.52% |

| Roadwork | 97 | 52.72% |

| Delay | 22 | 11.96% |

| Route change | 10 | 5.43% |

| Accessibility | 5 | 2.72% |



**Important note:** Categories can overlap because a single disruption message may match multiple keywords. Therefore, category percentages do not add up to 100%.



## Project Structure



```text

stockholm-commute-reliability/

│

├── README.md

│

└── stockholm_commute_dbt/

&#x20;   ├── models/

&#x20;   │   ├── silver/

&#x20;   │   │   ├── schema.yml

&#x20;   │   │   └── stg_sl_deviations.sql

&#x20;   │   │

&#x20;   │   └── gold/

&#x20;   │       ├── schema.yml

&#x20;   │       └── gold_deviation_category_summary.sql

&#x20;   │

&#x20;   ├── seeds/

&#x20;   │   └── deviation_keywords.csv

&#x20;   │

&#x20;   └── dbt_project.yml

```



## Future Improvements



- Add time-based disruption analysis.

- Analyze disruptions by transport line and stop.

- Incorporate weather data to explore potential relationships with disruptions.

- Expand the Power BI dashboard with additional filters and visualizations.

- Automate data ingestion and transformation workflows.



## Author



Developed as a data analytics portfolio project using Databricks, dbt, SQL, and Power BI.


