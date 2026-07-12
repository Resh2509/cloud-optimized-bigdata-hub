from pathlib import Path
import sys

from loguru import logger

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from warehouse.db_connection import DatabaseConnection


def create_views():

    db = DatabaseConnection()
    conn = db.connect()
    cur = conn.cursor()

    logger.info("Creating Analytics Views...")

    # ------------------------------
    # Revenue View
    # ------------------------------

    cur.execute("""

    CREATE OR REPLACE VIEW analytics.v_revenue_summary AS

    SELECT

        purchase_year,

        purchase_month,

        COUNT(*) AS total_orders,

        ROUND(SUM(total_value),2) AS revenue,

        ROUND(AVG(total_value),2) AS avg_order_value

    FROM analytics.fact_sales

    GROUP BY purchase_year,purchase_month

    ORDER BY purchase_year,purchase_month;

    """)

    # ------------------------------
    # Product View
    # ------------------------------

    cur.execute("""

    CREATE OR REPLACE VIEW analytics.v_product_sales AS

    SELECT

        p.category,

        COUNT(*) AS total_items,

        ROUND(SUM(f.total_value),2) AS revenue

    FROM analytics.fact_sales f

    JOIN analytics.dim_product p

    ON f.product_id=p.product_id

    GROUP BY p.category

    ORDER BY revenue DESC;

    """)

    # ------------------------------
    # Customer View
    # ------------------------------

    cur.execute("""

    CREATE OR REPLACE VIEW analytics.v_customer_summary AS

    SELECT

        customer_id,

        COUNT(*) AS total_orders,

        ROUND(SUM(total_value),2) AS revenue

    FROM analytics.fact_sales

    GROUP BY customer_id

    ORDER BY revenue DESC;

    """)

    # ------------------------------
    # Seller View
    # ------------------------------

    cur.execute("""

    CREATE OR REPLACE VIEW analytics.v_seller_summary AS

    SELECT

        seller_id,

        COUNT(*) AS products_sold,

        ROUND(SUM(total_value),2) AS revenue

    FROM analytics.fact_sales

    GROUP BY seller_id

    ORDER BY revenue DESC;

    """)

    # ------------------------------
    # Delivery View
    # ------------------------------

    cur.execute("""

    CREATE OR REPLACE VIEW analytics.v_delivery_summary AS

    SELECT

        AVG(delivery_days) avg_delivery_days,

        SUM(CASE WHEN late_delivery THEN 1 ELSE 0 END) late_orders,

        COUNT(*) total_orders

    FROM analytics.fact_sales;

    """)

    conn.commit()

    cur.close()
    conn.close()

    logger.success("Analytics Views Created Successfully")


if __name__ == "__main__":
    create_views()