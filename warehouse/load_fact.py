from psycopg2.extras import execute_values
from warehouse.db_connection import DatabaseConnection

from pathlib import Path
import sys

import pandas as pd
from loguru import logger

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.settings import CSV_OUTPUT_DIR


class FactLoader:

    def __init__(self):

        self.orders = None
        self.order_items = None
        self.payments = None
        self.fact_df = None

    # --------------------------------------------------
    # Load Processed CSV Files
    # --------------------------------------------------

    def load_data(self):

        logger.info("Loading processed datasets...")

        self.orders = pd.read_csv(
            CSV_OUTPUT_DIR / "olist_orders_dataset.csv"
        )

        self.order_items = pd.read_csv(
            CSV_OUTPUT_DIR / "olist_order_items_dataset.csv"
        )

        self.payments = pd.read_csv(
            CSV_OUTPUT_DIR / "olist_order_payments_dataset.csv"
        )

        logger.success("Datasets loaded successfully.")

        logger.info(f"Orders       : {len(self.orders)}")
        logger.info(f"Order Items  : {len(self.order_items)}")
        logger.info(f"Payments     : {len(self.payments)}")

    # --------------------------------------------------
    # Aggregate Payments
    # --------------------------------------------------

    def aggregate_payments(self):

        logger.info("Aggregating payment records...")

        payment_summary = (
            self.payments
            .groupby("order_id", as_index=False)
            .agg({
                "payment_value": "sum",
                "payment_installments": "max",
                "payment_type": "first"
            })
        )

        self.payments = payment_summary

        logger.success(
            f"Aggregated into {len(self.payments)} unique orders."
        )

    # --------------------------------------------------
    # Merge Orders + Items
    # --------------------------------------------------

    def merge_orders_items(self):

        logger.info("Merging Orders with Order Items...")

        merged = pd.merge(

            self.order_items,

            self.orders,

            on="order_id",

            how="inner"

        )

        logger.success(
            f"Merged rows: {len(merged)}"
        )

        self.fact_df = merged

    # --------------------------------------------------
    # Merge Payments
    # --------------------------------------------------

    def merge_payments(self):

        logger.info("Joining payment information...")

        self.fact_df = pd.merge(

            self.fact_df,

            self.payments,

            on="order_id",

            how="left"

        )

        logger.success(
            f"Rows after payment merge: {len(self.fact_df)}"
        )

    # --------------------------------------------------
    # Prepare Fact Table
    # --------------------------------------------------

    def prepare_fact_table(self):

        logger.info("Preparing final fact table...")

        self.fact_df["purchase_date"] = pd.to_datetime(
            self.fact_df["order_purchase_timestamp"]
        ).dt.date

        # Convert 0/1 to Boolean
        self.fact_df["late_delivery"] = (
        self.fact_df["late_delivery"]
        .fillna(0)
        .astype(int)
        .astype(bool)
        )

        self.fact_df = self.fact_df[
            [
                "order_id",
                "order_item_id",
                "customer_id",
                "product_id",
                "seller_id",
                "order_status",
                "payment_type",
                "payment_installments",
                "payment_value",
                "price",
                "freight_value",
                "total_value",
                "shipping_percentage",
                "purchase_date",
                "purchase_year",
                "purchase_month",
                "purchase_day",
                "delivery_days",
                "late_delivery"
            ]
        ]
        print(self.fact_df.dtypes)

        logger.success("Fact table prepared.")

        logger.info(self.fact_df.head())

    # --------------------------------------------------
        # --------------------------------------------------
    # Load Fact Table into PostgreSQL
    # --------------------------------------------------

    def load_fact_table(self):

        logger.info("Connecting to PostgreSQL...")

        db = DatabaseConnection()

        connection = db.connect()

        cursor = connection.cursor()

        print("\n===== MAX VALUES =====")
        print(self.fact_df.select_dtypes(include=["number"]).max())
        print("======================\n")

        self.fact_df["payment_installments"] = (
        self.fact_df["payment_installments"]
        .fillna(0)
        .astype(int)
    )

        self.fact_df["delivery_days"] = (
        self.fact_df["delivery_days"]
        .fillna(0)
        .astype(int)
    )

        records = list(
            self.fact_df.itertuples(index=False, name=None)
        )
        print(records[0])
        sql = """
        INSERT INTO analytics.fact_sales
        (
            order_id,
            order_item_id,
            customer_id,
            product_id,
            seller_id,
            order_status,
            payment_type,
            payment_installments,
            payment_value,
            price,
            freight_value,
            total_value,
            shipping_percentage,
            purchase_date,
            purchase_year,
            purchase_month,
            purchase_day,
            delivery_days,
            late_delivery
        )
        VALUES %s;
        """

        execute_values(
            cursor,
            sql,
            records,
            page_size=5000
        )

        connection.commit()

        logger.success(
            f"{len(records)} rows inserted into fact_sales."
        )

        cursor.close()

        db.close()


    def run(self):

        self.load_data()

        self.aggregate_payments()

        self.merge_orders_items()

        self.merge_payments()

        self.prepare_fact_table()

        self.load_fact_table()


def main():

    loader = FactLoader()

    loader.run()


if __name__ == "__main__":
    main()