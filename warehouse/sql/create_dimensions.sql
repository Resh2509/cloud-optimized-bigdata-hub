CREATE SCHEMA IF NOT EXISTS analytics;

-------------------------------------------------
-- Customer Dimension
-------------------------------------------------

CREATE TABLE IF NOT EXISTS analytics.dim_customer (

    customer_key SERIAL PRIMARY KEY,

    customer_id VARCHAR(50) UNIQUE,

    customer_unique_id VARCHAR(50),

    city VARCHAR(100),

    state VARCHAR(5),

    zip_code INTEGER

);

-------------------------------------------------
-- Product Dimension
-------------------------------------------------

CREATE TABLE IF NOT EXISTS analytics.dim_product (

    product_key SERIAL PRIMARY KEY,

    product_id VARCHAR(50) UNIQUE,

    category VARCHAR(150),

    weight_g FLOAT,

    length_cm FLOAT,

    height_cm FLOAT,

    width_cm FLOAT,

    volume_cm3 FLOAT

);

-------------------------------------------------
-- Seller Dimension
-------------------------------------------------

CREATE TABLE IF NOT EXISTS analytics.dim_seller (

    seller_key SERIAL PRIMARY KEY,

    seller_id VARCHAR(50) UNIQUE,

    city VARCHAR(100),

    state VARCHAR(5)

);

-------------------------------------------------
-- Date Dimension
-------------------------------------------------

CREATE TABLE IF NOT EXISTS analytics.dim_date (

    date_key INTEGER PRIMARY KEY,

    full_date DATE,

    year INTEGER,

    quarter INTEGER,

    month INTEGER,

    day INTEGER,

    weekday VARCHAR(20)

);