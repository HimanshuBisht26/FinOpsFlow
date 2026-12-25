
import pandas as pd
from pathlib import Path


INPUT_PATH = "data/sample/azure/azure_cost_sample.csv"
OUTPUT_PATH = "data/processed/azure/focus_azure.parquet"


def normalize_azure_billing():

    print("\n========== AZURE BILLING NORMALIZATION ==========")

    # Read Azure billing data
    billing_data = pd.read_csv(INPUT_PATH)

    print("Source billing rows:", len(billing_data))

    # Create a new DataFrame for common fields
    focus_data = pd.DataFrame(index=billing_data.index)

    focus_data["Provider"] = "Azure"
    focus_data["BillingAccountId"] = billing_data["BillingAccountId"].astype(str)
    focus_data["BillingCurrency"] = billing_data["BillingCurrencyCode"]

    focus_data["BillingPeriodStart"] = billing_data["BillingPeriodStartDate"]
    focus_data["BillingPeriodEnd"] = billing_data["BillingPeriodEndDate"]

    focus_data["ChargePeriodStart"] = billing_data["Date"]
    focus_data["ChargePeriodEnd"] = billing_data["Date"]

    focus_data["ServiceName"] = billing_data["ServiceName"]
    focus_data["ResourceId"] = billing_data["ResourceId"]
    focus_data["ConsumedQuantity"] = billing_data["Quantity"]
    focus_data["BilledCost"] = billing_data["CostInBillingCurrency"]
    focus_data["ChargeDescription"] = billing_data["ProductName"]

    focus_data["ChargeCategory"] = "Usage"
    focus_data["EffectiveCost"] = focus_data["BilledCost"]

    # Creating output directory if it does not exist
    Path(OUTPUT_PATH).parent.mkdir(parents=True, exist_ok=True)

    # Saving the  normalized data
    focus_data.to_parquet(OUTPUT_PATH, index=False)

    print("Normalized rows:", len(focus_data))
    print("Normalized columns:", len(focus_data.columns))
    print("Output file:", OUTPUT_PATH)


if __name__ == "__main__":
    normalize_azure_billing()
