
import pandas as pd
from pathlib import Path


def profile_billing_dataset(file_path):
    """Inspect an AWS billing CSV dataset."""

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    print("\n========== FINOPSFLOW DATA PROFILER ==========")

    df = pd.read_csv(file_path, low_memory=False)

    print("\n1. DATASET OVERVIEW")
    print(f"Total rows: {df.shape[0]:,}")
    print(f"Total columns: {df.shape[1]:,}")

    print("\n2. SCHEMA INFORMATION")
    print(df.dtypes.to_string())

    print("\n3. MISSING VALUE ANALYSIS")
    missing_values = df.isnull().sum()
    print(missing_values[missing_values > 0].to_string()
          if missing_values.any() else "No missing values found.")

    service_column = "line_item_product_code"

    if service_column in df.columns:
        print("\n4. AWS SERVICE ANALYSIS")
        print(df[service_column].value_counts().to_string())

    cost_column = "line_item_unblended_cost"

    if cost_column in df.columns:
        costs = pd.to_numeric(df[cost_column], errors="coerce")
        print("\n5. COST ANALYSIS")
        print(f"Total cost: ${costs.sum():,.2f}")
        print(f"Invalid cost values: {costs.isna().sum()}")

    date_column = "line_item_usage_start_date"

    if date_column in df.columns:
        dates = pd.to_datetime(df[date_column], errors="coerce")
        print("\n6. BILLING PERIOD")
        print(f"Start date: {dates.min()}")
        print(f"End date: {dates.max()}")
        
        
            # Data quality checks
    print("\n7. DATA QUALITY CHECKS")

    required_columns = [
        "line_item_usage_start_date",
        "line_item_product_code",
        "line_item_unblended_cost",
        "line_item_currency_code"
    ]

    for column in required_columns:
        if column in df.columns:
            print(f"PASS: {column} exists")
        else:
            print(f"FAIL: {column} is missing")

    costs = pd.to_numeric(
        df["line_item_unblended_cost"], errors="coerce"
    )

    print(f"Negative cost records: {(costs < 0).sum()}")
    print(f"Duplicate rows: {df.duplicated().sum()}")

    print(
        "Currencies found:",
        df["line_item_currency_code"].dropna().unique()
    )

    print("\n========== PROFILING COMPLETED ==========")


if __name__ == "__main__":
    dataset_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "sample"
        / "aws"
        / "Dec2018-WorkshopCUR-00001.csv"
    )

    profile_billing_dataset(dataset_path)
    
 
    print("\n========== PROFILING COMPLETED ==========")
    
    
    
    
    