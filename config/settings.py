from pathlib import Path

# Project Root
BASE_DIR = Path(__file__).resolve().parent.parent

# Data Directories
DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
METADATA_DIR = DATA_DIR / "metadata"

# Logs
LOG_DIR = BASE_DIR / "logs"

WAREHOUSE_DIR = DATA_DIR / "warehouse"

# Output Formats
CSV_OUTPUT_DIR = PROCESSED_DIR / "csv"
PARQUET_OUTPUT_DIR = PROCESSED_DIR / "parquet"

CSV_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
PARQUET_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
WAREHOUSE_DIR.mkdir(parents=True, exist_ok=True)

DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "database": "cloud_bigdata_hib",
    "user": "postgres",
    "password": "1234"
}