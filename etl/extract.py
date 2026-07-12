from pathlib import Path
import sys

import pandas as pd
from loguru import logger

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.settings import RAW_DIR


class DataExtractor:
    """
    Reads all raw datasets from the data lake.
    """

    def __init__(self):
        self.datasets = {}

    def extract_dataset(self, file_path: Path):
        """
        Read a single CSV file.
        """

        logger.info(f"Reading {file_path.name}")

        try:
            df = pd.read_csv(file_path)

            logger.success(
                f"{file_path.name} loaded successfully "
                f"({len(df)} rows, {len(df.columns)} columns)"
            )

            return df

        except Exception as e:
            logger.error(f"Failed to load {file_path.name}")
            logger.exception(e)
            return None

    def extract_all(self):
        """
        Read every dataset from data/raw/.
        """

        csv_files = sorted(RAW_DIR.glob("*.csv"))

        if not csv_files:
            logger.error("No CSV files found in data/raw/")
            return {}

        for file in csv_files:

            dataframe = self.extract_dataset(file)

            if dataframe is not None:
                self.datasets[file.stem] = dataframe

        logger.success(
            f"Successfully loaded {len(self.datasets)} datasets."
        )

        return self.datasets


def main():

    extractor = DataExtractor()

    datasets = extractor.extract_all()

    print("\nLoaded Datasets\n")

    for name, df in datasets.items():

        print(f"{name}")

        print(df.head())

        print("-" * 70)


if __name__ == "__main__":
    main()