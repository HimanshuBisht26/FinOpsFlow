import pandas as pd
from pathlib import Path


REQUIRED_COLUMNS = [
    "Date",
    "TotalActiveUsers",
    "PremiumActiveUsers",
    "StandardActiveUsers",
    "TotalAPIRequests",
    "PremiumAPIRequests",
    "StandardAPIRequests"
]


def validate_telemetry(data):

    errors = []

    # Check required columns
    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in data.columns
    ]

    if missing:
        errors.append(f"Missing columns: {missing}")
        return errors

    # Check missing values
    if data[REQUIRED_COLUMNS].isnull().any().any():
        errors.append("Missing values detected")

    # Check duplicate dates
    if data["Date"].duplicated().any():
        errors.append("Duplicate dates detected")

    # Check positive user and API counts
    numeric_columns = REQUIRED_COLUMNS[1:]

    if (data[numeric_columns] < 0).any().any():
        errors.append("Negative values detected")

    # Check user totals
    if not (
        data["TotalActiveUsers"]
        == data["PremiumActiveUsers"]
        + data["StandardActiveUsers"]
    ).all():
        errors.append("User totals do not match")

    # Check API totals
    if not (
        data["TotalAPIRequests"]
        == data["PremiumAPIRequests"]
        + data["StandardAPIRequests"]
    ).all():
        errors.append("API request totals do not match")

    return errors


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parents[2]

    input_file = (
        project_root
        / "data/raw/telemetry/application_telemetry.csv"
    )

    output_file = (
        project_root
        / "data/processed/telemetry/application_telemetry.parquet"
    )

    data = pd.read_csv(input_file)

    data["Date"] = pd.to_datetime(data["Date"])

    errors = validate_telemetry(data)

    print("========== TELEMETRY VALIDATION ==========")

    if errors:
        for error in errors:
            print("FAILED:", error)

        raise ValueError("Telemetry validation failed")

    print("All telemetry validation checks PASSED")

    output_file.parent.mkdir(parents=True, exist_ok=True)

    data.to_parquet(output_file, index=False)

    print(f"\nTotal records processed: {len(data)}")
    print(f"Parquet saved to: {output_file}")