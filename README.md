# Vehicle Sales ETL & Analysis Project
End-to-end vehicle sales data pipeline using Python, SQL Server and Power BI.

## Project Overview

This project demonstrates an end-to-end data pipeline for cleaning, transforming, storing, and analyzing vehicle sales data.

The workflow includes:
- Data cleaning and transformation using Python
- Data storage using SQL Server
- Data analysis using SQL queries
- Data visualization using Power BI

---

## Tech Stack

- Python (Pandas)
- SQL Server
- Power BI
- GitHub

---

## Dataset

The dataset contains vehicle auction sales records with information such as:

- Vehicle make and model
- Vehicle year
- Selling price
- Market value (MMR)
- Vehicle type
- Transmission
- Location
- Sale date

Dataset size:
- 559,000+ vehicle sales records

---

## Data Pipeline

Raw Dataset  
↓  
Python ETL Process  
↓  
SQL Server Database  
↓  
Power BI Dashboard

---

## Data Cleaning & Transformation

The following transformations were performed:

- Removed records with missing selling price and sale date
- Filled missing categorical values
- Removed invalid sale year values
- Created sale year and sale month features
- Standardized location codes into full location names
- Validated cleaned data before loading into SQL Server

---

## SQL Analysis

SQL queries were used to analyze:

- Total vehicle sales
- Top vehicle brands
- Average selling price by brand
- Sales trend over time
- Vehicle price analysis
- Difference between MMR and selling price
- Sales distribution by location

---

## Power BI Dashboard

The dashboard includes:

### KPI Metrics
- Total Vehicles Sold
- Average Selling Price
- Total Brands
- Average MMR

### Visualizations

- Top Brands by Sales Volume
- Monthly Sales Trend
- Average Selling Price by Brand
- Average Price by Vehicle Type
- MMR vs Selling Price Analysis
- Location Sales Distribution

---

## Dashboard Preview

![Vehicle Sales Dashboard](dashboard/dashboard.png)

---

## Key Insights

- The dataset contains more than 559K vehicle sales transactions.
- Average selling price is approximately $13.61K.
- Average MMR value is approximately $13.77K.
- Vehicle prices vary across brands and vehicle categories.

---

## Project Structure

Vehicle-Sales-ETL-Analysis

├── python
│   └── vehicle_cleaning.py
│
├── sql
│   └── vehicle_sales_analysis.sql
│
├── dashboard
│   └── vehicle_sales_dashboard.png
│
└── README.md

