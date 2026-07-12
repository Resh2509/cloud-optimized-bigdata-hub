from pathlib import Path
import sys

from loguru import logger

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.settings import (
    CSV_OUTPUT_DIR,
    PARQUET_OUTPUT_DIR,
)


class DataLoader:
    """
    Saves transformed datasets to the processed data lake.
    """

    def __init__(self):
        pass

    def save_csv(self, name, df):

        output_file = CSV_OUTPUT_DIR / f"{name}.csv"

        df.to_csv(output_file, index=False)

        logger.success(f"CSV Saved -> {output_file.name}")

    def save_parquet(self, name, df):

        output_file = PARQUET_OUTPUT_DIR / f"{name}.parquet"

        df.to_parquet(
            output_file,
            index=False,
            engine="pyarrow"
        )

        logger.success(f"Parquet Saved -> {output_file.name}")

    def load_all(self, datasets):

        logger.info("Saving processed datasets...")

        for name, df in datasets.items():

            self.save_csv(name, df)

            self.save_parquet(name, df)

        logger.success("All processed datasets saved successfully.")