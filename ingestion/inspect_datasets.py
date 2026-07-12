import json
from pathlib import Path

import pandas as pd

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

from config.settings import RAW_DIR, METADATA_DIR
from config.logging_config import logger


def inspect_dataset(file_path: Path):
    """
    Reads a dataset and generates metadata.
    """

    logger.info(f"Reading {file_path.name}")

    df = pd.read_csv(file_path)

    metadata = {
        "dataset_name": file_path.stem,
        "file_name": file_path.name,
        "rows": len(df),
        "columns": len(df.columns),
        "size_mb": round(file_path.stat().st_size / (1024 * 1024), 2),
        "column_names": list(df.columns),
        "data_types": {col: str(dtype) for col, dtype in df.dtypes.items()},
        "missing_values": df.isnull().sum().to_dict(),
    }

    metadata_file = METADATA_DIR / f"{file_path.stem}_metadata.json"

    with open(metadata_file, "w") as f:
        json.dump(metadata, f, indent=4)

    logger.success(f"Metadata saved -> {metadata_file.name}")

    return {
        "Dataset": file_path.name,
        "Rows": len(df),
        "Columns": len(df.columns),
        "Missing Values": int(df.isnull().sum().sum()),
        "Size (MB)": round(file_path.stat().st_size / (1024 * 1024), 2),
    }


def main():

    logger.info("Starting Dataset Inspection")

    METADATA_DIR.mkdir(exist_ok=True)

    summary = []

    csv_files = sorted(RAW_DIR.glob("*.csv"))

    if not csv_files:
        logger.error("No CSV files found in data/raw/")
        return

    for csv_file in csv_files:
        try:
            result = inspect_dataset(csv_file)
            summary.append(result)
        except Exception as e:
            logger.error(f"Failed to inspect {csv_file.name}: {e}")

    summary_df = pd.DataFrame(summary)

    summary_file = METADATA_DIR / "dataset_summary.csv"

    summary_df.to_csv(summary_file, index=False)

    print("\n================ DATASET SUMMARY ================\n")
    print(summary_df)

    logger.success("Inspection Completed Successfully")


if __name__ == "__main__":
    main()