CREATE TABLE IF NOT EXISTS analytics.fact_sales (

    sales_key SERIAL PRIMARY KEY,

    order_id VARCHAR(50),

    customer_id VARCHAR(50),

    product_id VARCHAR(50),

    seller_id VARCHAR(50),

    payment_value FLOAT,

    freight_value FLOAT,

    total_value FLOAT,

    purchase_date DATE,

    purchase_year INTEGER,

    purchase_month INTEGER,

    purchase_day VARCHAR(20)
);