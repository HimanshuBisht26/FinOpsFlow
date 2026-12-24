import duckdb
import pandas as pd
from pathlib import Path


DATABASE_PATH = "data/processed/aws/finopsflow.duckdb"
OUTPUT_PATH = "data/processed/aws/focus_aws.parquet"


def normalize_aws_billing():
    """Converting selected AWS billing fields into a FOCUS-aligned structure."""

    connection = duckdb.connect(DATABASE_PATH, read_only=True)

    query = """
    SELECT
        bill_payer_account_id,
        bill_billing_period_start_date,
        bill_billing_period_end_date,
        line_item_currency_code,
        line_item_usage_start_date,
        line_item_usage_end_date,
        line_item_product_code,
        line_item_resource_id,
        line_item_usage_amount,
        line_item_unblended_cost,
        line_item_line_item_type,
        line_item_line_item_description,
        reservation_effective_cost,
        reservation_unused_recurring_fee,
        reservation_unused_amortized_upfront_fee_for_billing_period
    FROM aws_billing
    """

    billing_data = connection.execute(query).df()
    connection.close()

    print("Source billing rows:", len(billing_data))
    
    focus_data = pd.DataFrame(index=billing_data.index)

    focus_data["Provider"] = "AWS"
    focus_data["BillingAccountId"] = (
        billing_data["bill_payer_account_id"].astype(str)
    )
    focus_data["BillingCurrency"] = billing_data["line_item_currency_code"]

    focus_data["BillingPeriodStart"] = billing_data[
        "bill_billing_period_start_date"
    ]
    focus_data["BillingPeriodEnd"] = billing_data[
        "bill_billing_period_end_date"
    ]

    focus_data["ChargePeriodStart"] = billing_data[
        "line_item_usage_start_date"
    ]
    focus_data["ChargePeriodEnd"] = billing_data[
        "line_item_usage_end_date"
    ]

    focus_data["ServiceName"] = billing_data["line_item_product_code"]
    focus_data["ResourceId"] = billing_data["line_item_resource_id"]
    focus_data["ConsumedQuantity"] = billing_data["line_item_usage_amount"]
    focus_data["BilledCost"] = billing_data["line_item_unblended_cost"]
    focus_data["ChargeDescription"] = (
        billing_data["line_item_line_item_description"]
    )

    focus_data["ChargeCategory"] = "Usage"

    focus_data.loc[
        billing_data["line_item_line_item_type"] == "RIFee",
        "ChargeCategory"
    ] = "Purchase"
    focus_data["EffectiveCost"] = billing_data["line_item_unblended_cost"]

    discounted_usage = (
        billing_data["line_item_line_item_type"] == "DiscountedUsage"
    )
    focus_data.loc[discounted_usage, "EffectiveCost"] = (
        billing_data.loc[discounted_usage, "reservation_effective_cost"]
    )

    reservation_fees = (
        billing_data["line_item_line_item_type"] == "RIFee"
    )
    focus_data.loc[reservation_fees, "EffectiveCost"] = (
        billing_data.loc[reservation_fees, "reservation_unused_recurring_fee"].fillna(0)
        + billing_data.loc[
            reservation_fees,
            "reservation_unused_amortized_upfront_fee_for_billing_period"
        ].fillna(0)
    )

    focus_data.to_parquet(OUTPUT_PATH, index=False)

    print("\n========== AWS FOCUS NORMALIZATION ==========")
    print("Normalized rows:", len(focus_data))
    print("Normalized columns:", len(focus_data.columns))
    print("Output file:", OUTPUT_PATH)


if __name__ == "__main__":
    normalize_aws_billing()