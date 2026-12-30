import pandas as pd
import argparse

REQUIRED_COLUMNS = {"id", "name", "email", "date"}


def load_records(file_path: str) -> pd.DataFrame:
    """Load records from a CSV file."""
    return pd.read_csv(file_path)


def validate_schema(records: pd.DataFrame) -> None:
    """Raise ValueError if any required column is missing."""
    missing_columns = REQUIRED_COLUMNS - set(records.columns)

    if missing_columns:
        raise ValueError(f"Missing required column: {sorted(missing_columns)}")


def detect_missing_records(records: pd.DataFrame) -> pd.DataFrame:
    """Return rows with at least one empty cell."""
    return records[records.isna().any(axis=1)]


def detect_duplicates(records: pd.DataFrame) -> pd.DataFrame:
    """Return every row whose id appears more than once."""
    return records[records.duplicated(subset=["id"], keep=False)]


def detect_invalid_dates(records: pd.DataFrame) -> pd.DataFrame:
    """Return rows with a date that can't be parsed, ignoring empty dates."""
    converted_dates = pd.to_datetime(records["date"], errors="coerce")

    failed_conversion = converted_dates.isna()
    was_not_empty = records["date"].notna()

    return records[failed_conversion & was_not_empty]


def generate_report(records: pd.DataFrame) -> dict[str, int]:
    """Count the total, problematic and valid records."""
    missing_records = detect_missing_records(records)
    duplicate_records = detect_duplicates(records)
    invalid_dates = detect_invalid_dates(records)

    # A set counts a row once, even if it has several problems
    problematic_indexes = (
        set(missing_records.index)
        | set(duplicate_records.index)
        | set(invalid_dates.index)
    )

    is_problematic = records.index.isin(problematic_indexes)
    problematic_records = records[is_problematic]
    valid_records = records[~is_problematic]

    return {
        "total_records": len(records),
        "missing_records": len(missing_records),
        "duplicate_records": len(duplicate_records),
        "invalid_dates": len(invalid_dates),
        "problematic_records": len(problematic_records),
        "valid_records": len(valid_records),
    }


def main(file_path) -> None:
    """Load, validate and report on the records file."""
    try:
        records = load_records(file_path)
        validate_schema(records)

        report = generate_report(records)
        print(report)
    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
    description="Validate CSV records and generate a summary report"
    )

    parser.add_argument(
    "file_path",
    nargs="?",
    default="data/records.csv",
    help="Path to the CSV file to validate."
    )

    args = parser.parse_args()
    main(args.file_path)