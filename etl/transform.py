from pathlib import Path
import sys

import numpy as np
import pandas as pd
from loguru import logger

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


class DataTransformer:

    def __init__(self):

        self.transformed_data = {}

    # ------------------------------------
    # Orders
    # ------------------------------------

    def transform_orders(self, df):

        logger.info("Transforming Orders")

        df["purchase_year"] = (
            df["order_purchase_timestamp"].dt.year
        )

        df["purchase_month"] = (
            df["order_purchase_timestamp"].dt.month
        )

        df["purchase_day"] = (
            df["order_purchase_timestamp"].dt.day_name()
        )

        df["purchase_hour"] = (
            df["order_purchase_timestamp"].dt.hour
        )

        df["delivery_days"] = (
            df["order_delivered_customer_date"]
            -
            df["order_purchase_timestamp"]
        ).dt.days

        df["estimated_delivery_days"] = (
            df["order_estimated_delivery_date"]
            -
            df["order_purchase_timestamp"]
        ).dt.days

        df["late_delivery"] = np.where(
            df["delivery_days"] >
            df["estimated_delivery_days"],
            1,
            0
        )

        return df

    # ------------------------------------
    # Order Items
    # ------------------------------------

    def transform_order_items(self, df):

        logger.info("Transforming Order Items")

        df["total_value"] = (
            df["price"]
            +
            df["freight_value"]
        )

        df["shipping_percentage"] = (
            df["freight_value"]
            /
            df["total_value"]
        ) * 100

        return df

    # ------------------------------------
    # Payments
    # ------------------------------------

    def transform_payments(self, df):

        logger.info("Transforming Payments")

        df["high_value_payment"] = np.where(
            df["payment_value"] >= 500,
            "Yes",
            "No"
        )

        return df

    # ------------------------------------
    # Reviews
    # ------------------------------------

    def transform_reviews(self, df):

        logger.info("Transforming Reviews")

        df["review_sentiment"] = np.where(
            df["review_score"] >= 4,
            "Positive",
            np.where(
                df["review_score"] == 3,
                "Neutral",
                "Negative"
            )
        )

        return df

    # ------------------------------------
    # Products
    # ------------------------------------

    def transform_products(self, df):

        logger.info("Transforming Products")

        df["product_volume_cm3"] = (
            df["product_length_cm"]
            *
            df["product_height_cm"]
            *
            df["product_width_cm"]
        )

        return df

    # ------------------------------------
    # Customers
    # ------------------------------------

    def transform_customers(self, df):

        logger.info("Transforming Customers")

        df["region"] = (
            df["customer_state"]
        )

        return df

    # ------------------------------------
    # Main
    # ------------------------------------

    def transform_all(self, datasets):

        self.transformed_data["olist_orders_dataset"] = (
            self.transform_orders(
                datasets["olist_orders_dataset"]
            )
        )

        self.transformed_data["olist_order_items_dataset"] = (
            self.transform_order_items(
                datasets["olist_order_items_dataset"]
            )
        )

        self.transformed_data["olist_order_payments_dataset"] = (
            self.transform_payments(
                datasets["olist_order_payments_dataset"]
            )
        )

        self.transformed_data["olist_order_reviews_dataset"] = (
            self.transform_reviews(
                datasets["olist_order_reviews_dataset"]
            )
        )

        self.transformed_data["olist_products_dataset"] = (
            self.transform_products(
                datasets["olist_products_dataset"]
            )
        )

        self.transformed_data["olist_customers_dataset"] = (
            self.transform_customers(
                datasets["olist_customers_dataset"]
            )
        )

        self.transformed_data["olist_sellers_dataset"] = (
            datasets["olist_sellers_dataset"]
        )

        self.transformed_data["olist_geolocation_dataset"] = (
            datasets["olist_geolocation_dataset"]
        )

        self.transformed_data[
            "product_category_name_translation"
        ] = datasets[
            "product_category_name_translation"
        ]

        logger.success("Transformation Completed")

        return self.transformed_data