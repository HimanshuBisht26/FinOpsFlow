# AWS Billing to FOCUS Mapping

## 1. Introduction

In this part of FinOpsFlow, I worked on converting AWS billing data into a more organized format using selected FOCUS fields.

The original AWS billing file contains many columns, so it can be difficult to use directly for cost analysis. To make the data easier to work with, I created a Python script that reads the billing data from DuckDB and maps important fields into a common structure.

The converted data is saved as a Parquet file, which we can use in the next stages of the project.

### Work completed

- Source dataset contains 91,264 billing records.
- Used Python, Pandas and DuckDB for normalization.
- Selected important AWS billing columns.
- Mapped them to FOCUS-style column names.
- Saved the output in Parquet format.

**Input:** AWS billing data stored in DuckDB.

**Output:** `data/processed/aws/focus_aws.parquet`

This is my initial implementation of AWS-to-FOCUS mapping. Some fields and cost calculations still need further checking before calling it fully FOCUS 1.0 compliant.

## 2. Field Mapping

I selected the billing fields that are useful for cost analysis and mapped them to common column names.

| AWS source column | New column name |
|---|---|
| bill_payer_account_id | BillingAccountId |
| line_item_currency_code | BillingCurrency |
| bill_billing_period_start_date | BillingPeriodStart |
| bill_billing_period_end_date | BillingPeriodEnd |
| line_item_usage_start_date | ChargePeriodStart |
| line_item_usage_end_date | ChargePeriodEnd |
| line_item_product_code | ServiceName |
| line_item_resource_id | ResourceId |
| line_item_usage_amount | ConsumedQuantity |
| line_item_unblended_cost | BilledCost |
| line_item_line_item_description | ChargeDescription |

I also added a Provider column with the value AWS so that the data source can be identified easily.

## 3. Cost Calculation

AWS billing data contains different types of charges. I used the line item type to decide which cost value should be used for the initial EffectiveCost calculation.

The logic used in my Python script is:

- **Usage:** Uses the unblended cost.
- **DiscountedUsage:** Uses the reservation effective cost.
- **RIFee:** Uses the unused recurring fee and unused amortized upfront fee.

I also added a ChargeCategory column. Normal usage records are marked as Usage, while RIFee records are marked as Purchase.

These calculations are part of my initial implementation. The reservation cost treatment still needs further validation to make sure there is no double counting and that it follows the complete FOCUS 1.0 rules.

## 4. Testing and Results

After writing the normalization code, I ran it on the AWS billing dataset and checked the generated Parquet file.

The following results were obtained:

| Check | Result |
|---|---:|
| Total source records | 91,264 |
| Total normalized records | 91,264 |
| Number of providers | 1 |
| Total BilledCost | $408.38 |
| Calculated EffectiveCost | $539.85 |

I also checked the billing records based on their line item types.

The dataset contains Usage, DiscountedUsage and RIFee records. This helped me understand how AWS represents regular usage and Reserved Instance charges.

The difference between BilledCost and EffectiveCost is related to the cost treatment used for Reserved Instances. I have kept this calculation as an initial implementation and will review it further before considering it fully validated.

## 5. Additional Data Quality Checks

As part of the Day 9 work, I performed additional checks on the normalized output using DuckDB.

Some of the results were:

- All 91,264 source records were retained in the normalized Parquet file.
- No exact duplicate rows were found.
- No missing values were found in the key account, currency, date and cost fields checked.
- No invalid usage date ranges were found.
- No negative BilledCost or EffectiveCost values were found.
- 18,300 records did not contain a ResourceId. These records need to be considered in the context of shared or account-level charges rather than automatically treated as invalid.

I also compared the cost totals calculated from the DuckDB database and the normalized Parquet file. Both returned the same BilledCost and EffectiveCost totals.

## 6. DuckDB Performance Check

I performed an initial query performance comparison between the DuckDB database table and the normalized Parquet file.

| Query | Execution time |
|---|---:|
| Matching DuckDB database query | 58.7951 seconds |
| Parquet aggregation query | 54.5839 seconds |

The Parquet query was approximately 7.2% faster in this initial test.

These timings are preliminary and based on individual runs on my local machine. More repeated tests would be needed before making a final performance comparison.

## 7. Current Limitations and Next Steps

At this stage, I have completed the basic AWS billing normalization. There are still some improvements to make.

- Add more FOCUS fields that are required for complete FOCUS 1.0 compatibility.
- Review the Reserved Instance cost calculation in more detail.
- Improve validation checks for missing values and incorrect cost values.
- Test the normalized data with more billing records.
- Repeat performance measurements under consistent conditions.

I will work on these improvements in the next stages of FinOpsFlow.

This completes the first version of the AWS billing normalization module and its initial audit.