from pathlib import Path
import sys
from loguru import logger

# Add project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from etl.extract import DataExtractor
from etl.clean import DataCleaner
from etl.transform import DataTransformer
from etl.load import DataLoader


class ETLPipeline:
    """
    End-to-end ETL Pipeline
    """

    def __init__(self):

        self.extractor = DataExtractor()
        self.cleaner = DataCleaner()
        self.transformer = DataTransformer()
        self.loader = DataLoader()

    def run(self):

        logger.info("=" * 60)
        logger.info("Starting ETL Pipeline")
        logger.info("=" * 60)

        # -----------------------
        # Extract
        # -----------------------
        datasets = self.extractor.extract_all()

        # -----------------------
        # Clean
        # -----------------------
        cleaned = self.cleaner.clean_all(datasets)

        # -----------------------
        # Transform
        # -----------------------
        transformed = self.transformer.transform_all(cleaned)

        # -----------------------
        # Load
        # -----------------------
        self.loader.load_all(transformed)

        logger.success("=" * 60)
        logger.success("ETL Pipeline Completed Successfully")
        logger.success("=" * 60)


def main():

    pipeline = ETLPipeline()

    pipeline.run()


if __name__ == "__main__":
    main()