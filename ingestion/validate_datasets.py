import sys
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config.settings import RAW_DIR
from ingestion.schemas import EXPECTED_SCHEMAS


def validate_dataset(file_path: Path):
    print("=" * 70)
    print(f"VALIDATING: {file_path.name}")
    print("=" * 70)

    # Check file exists
    if not file_path.exists():
        print("❌ File does not exist")
        return

    print("✅ File exists")

    # Check extension
    if file_path.suffix != ".csv":
        print("❌ Invalid file format")
        return

    print("✅ CSV format")

    df = pd.read_csv(file_path)

    # Check empty
    if df.empty:
        print("❌ Dataset is empty")
        return

    print(f"✅ Rows: {len(df)}")

    # Validate schema
    expected = EXPECTED_SCHEMAS.get(file_path.name)

    if expected:

        missing_columns = []

        for column in expected:
            if column not in df.columns:
                missing_columns.append(column)

        if missing_columns:
            print("\n❌ Missing Columns")
            print(missing_columns)
        else:
            print("✅ Schema validation passed")

    # Duplicate rows
    duplicates = df.duplicated().sum()

    print(f"Duplicate Rows : {duplicates}")

    # Missing values
    print("\nMissing Values")

    missing = df.isnull().sum()

    missing = missing[missing > 0]

    if len(missing) == 0:
        print("None")
    else:
        print(missing)

    print("\nValidation Completed\n")


def main():

    csv_files = sorted(RAW_DIR.glob("*.csv"))

    for file in csv_files:
        validate_dataset(file)


if __name__ == "__main__":
    main()