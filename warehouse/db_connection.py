from pathlib import Path
import sys

import psycopg2
from psycopg2 import OperationalError
from loguru import logger

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


class DatabaseConnection:

    def __init__(self):

        self.host = "localhost"
        self.port = 5432
        self.database = "cloud_bigdata_hib"
        self.user = "postgres"

        # CHANGE THIS
        self.password = "1234"

        self.connection = None

    def connect(self):

        try:

            self.connection = psycopg2.connect(
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password
            )

            logger.success("Connected to PostgreSQL")

            return self.connection

        except OperationalError as e:

            logger.error(e)

            return None

    def close(self):

        if self.connection:

            self.connection.close()

            logger.info("Database connection closed")


def main():

    db = DatabaseConnection()

    connection = db.connect()

    if connection:

        print("Database Connected Successfully")

        db.close()


if __name__ == "__main__":
    main()