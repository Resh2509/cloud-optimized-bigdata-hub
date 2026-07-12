from pathlib import Path
import sys

from loguru import logger

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from warehouse.db_connection import DatabaseConnection


SQL_DIR = Path(__file__).parent / "sql"


def execute_sql(cursor, file_name):

    sql_file = SQL_DIR / file_name

    with open(sql_file, "r", encoding="utf-8") as file:
        sql = file.read()

    cursor.execute(sql)

    logger.success(f"{file_name} executed successfully")


def main():

    db = DatabaseConnection()

    connection = db.connect()

    if connection is None:
        return

    cursor = connection.cursor()

    execute_sql(cursor, "create_dimensions.sql")
    execute_sql(cursor, "create_fact.sql")

    connection.commit()

    cursor.close()

    db.close()

    logger.success("Warehouse tables created successfully.")


if __name__ == "__main__":
    main()