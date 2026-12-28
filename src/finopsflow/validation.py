
import pandas as pd


REQUIRED_COLUMNS = [
    "Provider",
    "BillingAccountId",
    "BillingCurrency",
    "BillingPeriodStart",
    "BillingPeriodEnd",
    "ChargePeriodStart",
    "ChargePeriodEnd",
    "ServiceName",
    "BilledCost",
    "EffectiveCost",
]


def validate_billing_data(data, expected_provider=None):

    results = {}

    # 1. Required columns
    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in data.columns
    ]

    results["required_columns"] = len(missing_columns) == 0

    if missing_columns:
        return results

    # 2. Missing critical values
    critical_columns = [
        "Provider",
        "BillingAccountId",
        "BillingCurrency",
        "BillingPeriodStart",
        "BillingPeriodEnd",
        "ChargePeriodStart",
        "ChargePeriodEnd",
        "ServiceName",
        "BilledCost",
        "EffectiveCost",
    ]

    missing_values = data[critical_columns].isna().sum().sum()

    results["missing_critical_values"] = missing_values == 0

    # 3. Numeric and finite cost validation
    billed = pd.to_numeric(data["BilledCost"], errors="coerce")
    effective = pd.to_numeric(data["EffectiveCost"], errors="coerce")

    results["valid_cost_values"] = (
        billed.notna().all()
        and effective.notna().all()
        and billed.map(lambda x: pd.notna(x) and abs(x) != float("inf")).all()
        and effective.map(lambda x: pd.notna(x) and abs(x) != float("inf")).all()
    )

    # 4. Date validation
    date_pairs = [
        ("BillingPeriodStart", "BillingPeriodEnd"),
        ("ChargePeriodStart", "ChargePeriodEnd"),
    ]

    valid_dates = True

    for start_col, end_col in date_pairs:
        start = pd.to_datetime(data[start_col], errors="coerce", utc=True)
        end = pd.to_datetime(data[end_col], errors="coerce", utc=True)

        if start.isna().any() or end.isna().any():
            valid_dates = False
        elif (start > end).any():
            valid_dates = False

    results["valid_date_ranges"] = valid_dates

    # 5. Provider validation
    results["provider_consistency"] = (
        data["Provider"].notna().all()
        and (
            data["Provider"].eq(expected_provider).all()
            if expected_provider
            else data["Provider"].nunique() == 1
        )
    )

    # 6. Normalized duplicate audit
    duplicate_rows = int(data.duplicated().sum())

    duplicate_groups = int(
    data[data.duplicated(keep=False)]
    .groupby(list(data.columns), dropna=False)
    .ngroups
)

    results["normalized_duplicate_rows"] = duplicate_rows
    results["normalized_duplicate_groups"] = duplicate_groups

    return results



def print_validation_report(name, data, expected_provider):

    print(f"\n========== {name} VALIDATION ==========")
    print("Total records:", len(data))

    results = validate_billing_data(data, expected_provider)

    print("\n---------- QUALITY CHECKS ----------")

    for check, passed in results.items():
        if check.startswith("normalized_duplicate_"):
            continue

        status = "PASSED" if passed else "FAILED"
        print(f"{check}: {status}")

    print("\n---------- DUPLICATE AUDIT ----------")
    print("Normalized duplicate rows:",
          results.get("normalized_duplicate_rows", 0))
    print("Normalized duplicate groups:",
          results.get("normalized_duplicate_groups", 0))

    quality_checks = {
        key: value
        for key, value in results.items()
        if not key.startswith("normalized_duplicate_")
    }

    overall = all(quality_checks.values()) and len(quality_checks) > 0

    print("\nOverall result:", "PASSED" if overall else "FAILED")

    return overall


    


if __name__ == "__main__":

    aws_data = pd.read_parquet(
        "data/processed/aws/focus_aws.parquet"
    )

    azure_data = pd.read_parquet(
        "data/processed/azure/focus_azure.parquet"
    )

    aws_result = print_validation_report(
        "AWS", aws_data, "AWS"
    )

    azure_result = print_validation_report(
        "AZURE", azure_data, "Azure"
    )

    print("\n========== FINAL VALIDATION ==========")

    if aws_result and azure_result:
        print("Both cloud datasets passed validation.")
    else:
        print("One or more cloud datasets failed validation.")
