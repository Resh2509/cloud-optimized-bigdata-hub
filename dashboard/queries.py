REVENUE_QUERY = """
SELECT *
FROM analytics.v_revenue_summary;
"""

PRODUCT_QUERY = """
SELECT *
FROM analytics.v_product_sales;
"""

CUSTOMER_QUERY = """
SELECT *
FROM analytics.v_customer_summary
LIMIT 20;
"""

SELLER_QUERY = """
SELECT *
FROM analytics.v_seller_summary
LIMIT 20;
"""

DELIVERY_QUERY = """
SELECT *
FROM analytics.v_delivery_summary;
"""