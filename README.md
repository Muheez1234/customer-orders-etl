# Customer Orders ETL Pipeline

## Project Overview

This project is a Python-based ETL (Extract, Transform, Load) pipeline that processes customer order data from a CSV file and loads the cleaned data into a SQL Server database.

The pipeline extracts raw order data, cleans and transforms the data, performs data quality validation, and incrementally loads new records into SQL Server while preventing duplicate orders.


## ETL Workflow

### 1. Extract
- Reads customer order data from `orders.csv` using Pandas.

### 2. Transform
- Removes duplicate records.
- Handles missing product prices using the average price for each product.
- Handles missing quantities using the median quantity.
- Standardizes product categories.
- Converts columns to appropriate data types.
- Converts order dates to datetime format.
- Calculates `total_amount` for each order.

### 3. Validate
- Checks for duplicate order IDs.
- Checks for missing values.
- Checks for invalid prices.
- Checks for invalid quantities.
- Stops the pipeline if data validation fails.

### 4. Load
- Connects Python to SQL Server using `pyodbc`.
- Checks whether an order already exists in the database.
- Inserts only new orders.
- Skips existing orders to prevent duplicates.

### 5. Logging and Error Handling
- Records pipeline activity in a log file.
- Uses `try/except` to handle pipeline errors.
- Records detailed exceptions for debugging.

## Technologies Used

- Python
- Pandas
- SQL Server
- pyodbc
- Jupyter Notebook
- Git and GitHub

## Project Structure

customer_orders_etl/
│
├── orders.csv
├── orders_etl_exploration.ipynb
├── etl_pipeline.py
├── requirements.txt
├── .gitignore
└── README.md


## How to Run the Project

1. Clone the repository.

2. Install the required Python packages:

   pip install -r requirements.txt

3. Make sure SQL Server is running and the `DataEngineering` database and `Orders` table have been created.

4. Run the ETL pipeline:

   python etl_pipeline.py

5. The pipeline will extract, transform, validate, and load the customer order data into SQL Server.

## Skills Demonstrated

- Python programming
- Data cleaning and transformation with Pandas
- Data validation and quality checks
- ETL pipeline development
- Incremental data loading
- SQL Server database integration
- Error handling with `try/except`
- Pipeline logging and debugging
- Dependency management with `requirements.txt`
- Version control with Git and GitHub

## Power BI Dashboard

The cleaned customer orders data was analyzed and visualized in Power BI to provide insights into sales performance, customer spending, product performance, and revenue trends.

### Key Metrics
- Total Revenue: ₦3.74M
- Total Orders: 10
- Average Order Value: ₦373.50K

### Dashboard Features
- Revenue by Product
- Revenue by Category
- Customer Spending Analysis
- Revenue Trend Over Time
- Interactive Category Slicer
- DAX measures for business calculations and filter context

### DAX Concepts Used
- SUM
- DISTINCTCOUNT
- AVERAGE
- CALCULATE
- DIVIDE
- REMOVEFILTERS

### Dashboard Preview

![Customer Orders Sales Dashboard](powerbi/customer_orders_dashboard.png)
