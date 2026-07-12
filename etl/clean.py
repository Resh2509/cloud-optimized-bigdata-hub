from pathlib import Path
import sys

import pandas as pd
from loguru import logger

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


class DataCleaner:
    """
    Cleans all extracted datasets.
    """

    def __init__(self):
        self.cleaned_data = {}

    # -----------------------------
    # Generic Cleaning
    # -----------------------------
    def basic_cleaning(self, df: pd.DataFrame):

        # Remove duplicate rows
        df = df.drop_duplicates()

        # Remove leading/trailing spaces from column names
        df.columns = df.columns.str.strip()

        return df

    # -----------------------------
    # Customers
    # -----------------------------
    def clean_customers(self, df):

        logger.info("Cleaning Customers Dataset")

        df = self.basic_cleaning(df)

        df["customer_city"] = (
            df["customer_city"]
            .astype(str)
            .str.title()
            .str.strip()
        )

        df["customer_state"] = (
            df["customer_state"]
            .astype(str)
            .str.upper()
            .str.strip()
        )

        return df

    # -----------------------------
    # Orders
    # -----------------------------
    def clean_orders(self, df):

        logger.info("Cleaning Orders Dataset")

        df = self.basic_cleaning(df)

        date_columns = [
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]

        for column in date_columns:
            df[column] = pd.to_datetime(df[column], errors="coerce")

        return df

    # -----------------------------
    # Order Items
    # -----------------------------
    def clean_order_items(self, df):

        logger.info("Cleaning Order Items Dataset")

        df = self.basic_cleaning(df)

        df["price"] = pd.to_numeric(
            df["price"],
            errors="coerce"
        )

        df["freight_value"] = pd.to_numeric(
            df["freight_value"],
            errors="coerce"
        )

        return df

    # -----------------------------
    # Payments
    # -----------------------------
    def clean_payments(self, df):

        logger.info("Cleaning Payments Dataset")

        df = self.basic_cleaning(df)

        df["payment_value"] = pd.to_numeric(
            df["payment_value"],
            errors="coerce"
        )

        return df

    # -----------------------------
    # Products
    # -----------------------------
    def clean_products(self, df):

        logger.info("Cleaning Products Dataset")

        df = self.basic_cleaning(df)

        df["product_category_name"] = (
            df["product_category_name"]
            .fillna("Unknown")
        )

        return df

    # -----------------------------
    # Reviews
    # -----------------------------
    def clean_reviews(self, df):

        logger.info("Cleaning Reviews Dataset")

        df = self.basic_cleaning(df)

        df["review_comment_title"] = (
            df["review_comment_title"]
            .fillna("")
        )

        df["review_comment_message"] = (
            df["review_comment_message"]
            .fillna("")
        )

        return df

    # -----------------------------
    # Sellers
    # -----------------------------
    def clean_sellers(self, df):

        logger.info("Cleaning Sellers Dataset")

        df = self.basic_cleaning(df)

        df["seller_city"] = (
            df["seller_city"]
            .astype(str)
            .str.title()
        )

        return df

    # -----------------------------
    # Geolocation
    # -----------------------------
    def clean_geolocation(self, df):

        logger.info("Cleaning Geolocation Dataset")

        df = self.basic_cleaning(df)

        return df

    # -----------------------------
    # Category Translation
    # -----------------------------
    def clean_categories(self, df):

        logger.info("Cleaning Category Dataset")

        df = self.basic_cleaning(df)

        return df

    # -----------------------------
    # Main Cleaning Function
    # -----------------------------
    def clean_all(self, datasets):

        self.cleaned_data["olist_customers_dataset"] = (
            self.clean_customers(
                datasets["olist_customers_dataset"]
            )
        )

        self.cleaned_data["olist_orders_dataset"] = (
            self.clean_orders(
                datasets["olist_orders_dataset"]
            )
        )

        self.cleaned_data["olist_order_items_dataset"] = (
            self.clean_order_items(
                datasets["olist_order_items_dataset"]
            )
        )

        self.cleaned_data["olist_order_payments_dataset"] = (
            self.clean_payments(
                datasets["olist_order_payments_dataset"]
            )
        )

        self.cleaned_data["olist_products_dataset"] = (
            self.clean_products(
                datasets["olist_products_dataset"]
            )
        )

        self.cleaned_data["olist_order_reviews_dataset"] = (
            self.clean_reviews(
                datasets["olist_order_reviews_dataset"]
            )
        )

        self.cleaned_data["olist_sellers_dataset"] = (
            self.clean_sellers(
                datasets["olist_sellers_dataset"]
            )
        )

        self.cleaned_data["olist_geolocation_dataset"] = (
            self.clean_geolocation(
                datasets["olist_geolocation_dataset"]
            )
        )

        self.cleaned_data["product_category_name_translation"] = (
            self.clean_categories(
                datasets["product_category_name_translation"]
            )
        )

        logger.success("All datasets cleaned successfully.")

        return self.cleaned_data