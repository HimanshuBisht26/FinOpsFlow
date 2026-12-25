
import pandas as pd


AWS_PATH = "data/processed/aws/focus_aws.parquet"
AZURE_PATH = "data/processed/azure/focus_azure.parquet"


def validate_cross_cloud():

    print("\n========== CROSS-CLOUD VALIDATION ==========")

    aws_data = pd.read_parquet(AWS_PATH)
    azure_data = pd.read_parquet(AZURE_PATH)

    print("AWS records:", len(aws_data))
    print("Azure records:", len(azure_data))

    # Compare normalized column structures
    aws_columns = set(aws_data.columns)
    azure_columns = set(azure_data.columns)

    if aws_columns == azure_columns:
        print("\nSchema validation: PASSED")
    else:
        print("\nSchema validation: FAILED")
        print("Missing in Azure:", aws_columns - azure_columns)
        print("Extra in Azure:", azure_columns - aws_columns)

    # Check provider names
    print("\nProvider validation:")

    print("AWS providers:", aws_data["Provider"].unique())
    print("Azure providers:", azure_data["Provider"].unique())

    # Combine both normalized datasets
    combined_data = pd.concat(
        [aws_data, azure_data],
        ignore_index=True
    )

    print("\n========== COMBINED CLOUD SUMMARY ==========")

    print("Total records:", len(combined_data))

    print("\nRecords by provider:")
    print(combined_data["Provider"].value_counts())

    print("\nBilled cost by provider:")
    print(
        combined_data.groupby("Provider")["BilledCost"]
        .sum()
        .round(2)
    )

    print("\nEffective cost by provider:")
    print(
        combined_data.groupby("Provider")["EffectiveCost"]
        .sum()
        .round(2)
    )


if __name__ == "__main__":
    validate_cross_cloud()
