# Sales Analytics Dashboard

An interactive sales analytics dashboard built with Python and Streamlit to explore sales performance, profitability, and business trends.

## Project Overview

This project provides an interactive view of sales data, allowing users to analyze performance across regions, product categories, and time periods.

## Key Features

- Interactive filters for region, category, and date range
- Key Performance Indicators (KPIs):
  - Total Sales
  - Total Profit
  - Average Sale per Order
  - Loss-Making Orders
- Monthly sales trend analysis
- Sales analysis by product category and region
- Profit distribution by region
- Sales and profit relationship analysis
- Category and region sales summary table
- Top 10 products analysis
- Automated business insights

## Technologies & Tools

- Python
- Streamlit
- Pandas
- NumPy
- Plotly

## Data Preparation

The dashboard includes data cleaning steps such as:
- Date conversion
- Duplicate removal
- Region data standardization
- Missing value handling
- Profit and loss classification

## Project Files

- `dashboard_english.py` – Main Streamlit dashboard application
- `config.toml` – Streamlit theme configuration
- `sales_data.csv` – Input dataset required to run the dashboard

## How to Run

1. Install the required Python packages:

   `pip install streamlit pandas numpy plotly`

2. Make sure `sales_data.csv` is in the project directory.

3. Run the application:

   `streamlit run dashboard_english.py`


