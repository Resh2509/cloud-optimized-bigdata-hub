# ☁️ Cloud Optimized Big Data Hub

InternID : CITS5207

A complete end-to-end Big Data Engineering and Analytics platform built using Python, PostgreSQL, Streamlit, Power BI, and Apache Spark concepts.

The project extracts raw e-commerce data, validates and cleans it through an ETL pipeline, stores it in a PostgreSQL data warehouse using a Star Schema, and provides interactive dashboards for business analytics.

---

# 📌 Project Overview

This project demonstrates a complete cloud-inspired data engineering workflow:

- Data Ingestion
- Data Validation
- Data Cleaning
- ETL Pipeline
- PostgreSQL Data Warehouse
- Star Schema Design
- SQL Analytics
- Interactive Streamlit Dashboard
- Power BI Dashboard
- Cloud Architecture Design

Although implemented locally, the architecture is designed to map directly to cloud platforms such as AWS (S3, Glue, Redshift, Lambda, CloudWatch).

---

# 🚀 Features

- Automated ETL Pipeline
- Data Quality Validation
- Data Cleaning & Transformation
- PostgreSQL Star Schema
- Dimension & Fact Table Loading
- Business Analytics Views
- Interactive Streamlit Dashboard
- Power BI Business Intelligence Reports
- Modular Python Project Structure
- Cloud-Ready Architecture

---

# 🏗️ Project Architecture

```
Raw CSV Data
      │
      ▼
Data Validation
      │
      ▼
Data Cleaning
      │
      ▼
Processed CSV / Parquet
      │
      ▼
ETL Pipeline
      │
      ▼
PostgreSQL Data Warehouse
      │
      ▼
Analytics Views
      │
      ├────────► Streamlit Dashboard
      │
      └────────► Power BI Dashboard
```

---

# 🛠 Tech Stack

### Programming

- Python 3.11

### Database

- PostgreSQL 17

### Data Processing

- Pandas
- NumPy

### Visualization

- Streamlit
- Power BI

### Database Connectivity

- psycopg2

### Logging

- Loguru

### Cloud Concepts

- AWS S3 (Architecture Mapping)
- AWS Redshift
- AWS Glue
- AWS Lambda
- CloudWatch

### Version Control

- Git
- GitHub

---

# 📂 Project Structure

```
cloud_optimized_big_data_hub/

├── analytics/
├── api/
├── architecture/
├── config/
├── dashboard/
├── data/
│   ├── raw/
│   ├── processed/
│   └── warehouse/
├── docs/
├── etl/
├── ingestion/
├── logs/
├── notebooks/
├── reports/
├── screenshots/
├── spark_jobs/
├── warehouse/
└── requirements.txt
```

---

# 📊 Data Warehouse

## Dimension Tables

- dim_customer
- dim_product
- dim_seller
- dim_date

## Fact Table

- fact_sales

---

# 📈 Analytics Views

- Revenue Summary
- Customer Summary
- Product Sales
- Seller Summary
- Delivery Summary

---

# 📊 Dashboard Features

## Streamlit Dashboard

- Revenue Analytics
- Customer Insights
- Product Analysis
- Seller Performance
- Delivery Analytics
- Interactive Charts

## Power BI Dashboard

- KPI Cards
- Revenue Trends
- Sales Analysis
- Product Performance
- Seller Performance
- Customer Analytics

---

# ⚙️ ETL Pipeline

The ETL workflow consists of:

### 1. Data Validation

- Schema Validation
- Missing Value Detection
- Duplicate Detection

### 2. Data Cleaning

- Null Handling
- Feature Engineering
- Data Standardization

### 3. Data Transformation

- CSV Processing
- Parquet Conversion
- Aggregation

### 4. Warehouse Loading

- Dimension Loading
- Fact Loading
- Analytics View Creation

---

# 📸 Project Screenshots

## Streamlit Dashboard

> Add screenshot here

```
screenshots/streamlit_dashboard.png
```

---

## Power BI Dashboard

> Add screenshot here

```
screenshots/powerbi.png
```

---

## ETL Pipeline

> Add screenshot here

```
screenshots/pipeline.png
```

---

## PostgreSQL Warehouse

> Add warehouse screenshot here

---

# ▶️ Running the Project

## Clone Repository

```bash
git clone https://github.com/Resh2509/cloud-optimized-bigdata-hub.git
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run ETL Pipeline

```bash
python -m etl.pipeline
```

---

## Load Warehouse

```bash
python -m warehouse.create_tables

python -m warehouse.load_dimensions

python -m warehouse.load_fact

python -m warehouse.create_views
```

---

## Run Streamlit Dashboard

```bash
streamlit run dashboard/app.py
```

---

## Run FastAPI

```bash
uvicorn api.main:app --reload
```

---

# 📊 Dataset

Dataset Used:

**Brazilian E-Commerce Public Dataset by Olist**

Contains:

- Customers
- Orders
- Sellers
- Products
- Payments
- Reviews
- Geolocation

---

# 🎯 Learning Outcomes

This project demonstrates practical experience with:

- Data Engineering
- ETL Pipeline Development
- Data Validation
- Data Warehousing
- Star Schema Modeling
- PostgreSQL
- SQL Analytics
- Dashboard Development
- Power BI
- Streamlit
- Cloud Data Architecture
- Python Automation

---

# 🔮 Future Enhancements

- Apache Airflow Scheduling
- Apache Spark Processing
- Docker Deployment
- AWS S3 Integration
- AWS Redshift Deployment
- CI/CD Pipeline
- REST API Enhancements
- Real-Time Data Streaming

---

# 👩‍💻 Author

**Reshma R**

**LinkedIn**

https://www.linkedin.com/in/reshma-r-40b91630b

**GitHub**

https://github.com/Resh2509

---

⭐ If you found this project useful, consider giving it a star!
