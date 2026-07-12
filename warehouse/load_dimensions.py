from pathlib import Path
import sys

import pandas as pd
from loguru import logger
from psycopg2.extras import execute_values

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.settings import CSV_OUTPUT_DIR
from warehouse.db_connection import DatabaseConnection


class DimensionLoader:

    def __init__(self):

        db = DatabaseConnection()
        self.connection = db.connect()
        self.cursor = self.connection.cursor()

    # -------------------------------------
    # Customer Dimension
    # -------------------------------------

    def load_customers(self):

        logger.info("Loading Customer Dimension")

        df = pd.read_csv(
            CSV_OUTPUT_DIR / "olist_customers_dataset.csv"
        )

        df = df[
            [
                "customer_id",
                "customer_unique_id",
                "customer_city",
                "customer_state",
                "customer_zip_code_prefix"
            ]
        ].drop_duplicates()

        records = list(df.itertuples(index=False, name=None))

        sql = """
        INSERT INTO analytics.dim_customer
        (
            customer_id,
            customer_unique_id,
            city,
            state,
            zip_code
        )
        VALUES %s
        ON CONFLICT (customer_id) DO NOTHING;
        """

        execute_values(self.cursor, sql, records)

        logger.success(f"{len(records)} customers loaded.")

    # -------------------------------------
    # Product Dimension
    # -------------------------------------

    def load_products(self):

        logger.info("Loading Product Dimension")

        df = pd.read_csv(
            CSV_OUTPUT_DIR / "olist_products_dataset.csv"
        )

        if "product_volume_cm3" not in df.columns:
            df["product_volume_cm3"] = (
                df["product_length_cm"]
                * df["product_height_cm"]
                * df["product_width_cm"]
            )

        df = df[
            [
                "product_id",
                "product_category_name",
                "product_weight_g",
                "product_length_cm",
                "product_height_cm",
                "product_width_cm",
                "product_volume_cm3"
            ]
        ].drop_duplicates()

        records = list(df.itertuples(index=False, name=None))

        sql = """
        INSERT INTO analytics.dim_product
        (
            product_id,
            category,
            weight_g,
            length_cm,
            height_cm,
            width_cm,
            volume_cm3
        )
        VALUES %s
        ON CONFLICT (product_id) DO NOTHING;
        """

        execute_values(self.cursor, sql, records)

        logger.success(f"{len(records)} products loaded.")

    # -------------------------------------
    # Seller Dimension
    # -------------------------------------

    def load_sellers(self):

        logger.info("Loading Seller Dimension")

        df = pd.read_csv(
            CSV_OUTPUT_DIR / "olist_sellers_dataset.csv"
        )

        df = df[
            [
                "seller_id",
                "seller_city",
                "seller_state"
            ]
        ].drop_duplicates()

        records = list(df.itertuples(index=False, name=None))

        sql = """
        INSERT INTO analytics.dim_seller
        (
            seller_id,
            city,
            state
        )
        VALUES %s
        ON CONFLICT (seller_id) DO NOTHING;
        """

        execute_values(self.cursor, sql, records)

        logger.success(f"{len(records)} sellers loaded.")

    # -------------------------------------
    # Date Dimension
    # -------------------------------------

    def load_date_dimension(self):

        logger.info("Generating Date Dimension")

        orders = pd.read_csv(
            CSV_OUTPUT_DIR / "olist_orders_dataset.csv"
        )

        orders["order_purchase_timestamp"] = pd.to_datetime(
            orders["order_purchase_timestamp"]
        )

        dates = pd.DataFrame(
            {
                "full_date": orders["order_purchase_timestamp"].dt.date.unique()
            }
        )

        dates = dates.sort_values("full_date")

        dates["date_key"] = (
            pd.to_datetime(dates["full_date"])
            .dt.strftime("%Y%m%d")
            .astype(int)
        )

        dates["year"] = pd.to_datetime(
            dates["full_date"]
        ).dt.year

        dates["quarter"] = pd.to_datetime(
            dates["full_date"]
        ).dt.quarter

        dates["month"] = pd.to_datetime(
            dates["full_date"]
        ).dt.month

        dates["day"] = pd.to_datetime(
            dates["full_date"]
        ).dt.day

        dates["weekday"] = pd.to_datetime(
            dates["full_date"]
        ).dt.day_name()

        # IMPORTANT: Reorder columns to match SQL INSERT
        dates = dates[
            [
                "date_key",
                "full_date",
                "year",
                "quarter",
                "month",
                "day",
                "weekday"
            ]
        ]

        records = list(
            dates.itertuples(index=False, name=None)
        )

        sql = """
        INSERT INTO analytics.dim_date
        (
            date_key,
            full_date,
            year,
            quarter,
            month,
            day,
            weekday
        )
        VALUES %s
        ON CONFLICT (date_key) DO NOTHING;
        """

        execute_values(self.cursor, sql, records)

        logger.success(f"{len(records)} dates loaded.")

    # -------------------------------------
    # Run All
    # -------------------------------------

    def run(self):

        self.load_customers()
        self.load_products()
        self.load_sellers()
        self.load_date_dimension()

        self.connection.commit()

        self.cursor.close()
        self.connection.close()

        logger.success("Dimension Loading Completed")


def main():

    loader = DimensionLoader()

    loader.run()


if __name__ == "__main__":
    main()