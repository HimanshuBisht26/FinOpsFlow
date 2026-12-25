# Azure Billing to FOCUS Mapping

## 1. Introduction

In this part of FinOpsFlow, I am working on standardizing Azure billing data so that it can be compared with AWS billing data.

Azure Cost Management exports contain billing information in their own format. To make the data easier to analyze across cloud providers, I have planned a mapping between selected Azure fields and the common FOCUS-aligned structure used in this project.

The mapping is based on a representative Azure Cost Management export schema. Actual Azure billing data will be required for production-level validation.

## 2. Azure Field Mapping

| Azure billing field | Common field |
|---|---|
| BillingAccountId | BillingAccountId |
| BillingCurrencyCode | BillingCurrency |
| BillingPeriodStartDate | BillingPeriodStart |
| BillingPeriodEndDate | BillingPeriodEnd |
| Date | ChargePeriodStart |
| ServiceName | ServiceName |
| ResourceId | ResourceId |
| Quantity | ConsumedQuantity |
| CostInBillingCurrency | BilledCost |
| ProductName | ChargeDescription |
| Provider (constant) | Azure |

## 3. Normalization Approach

The Azure normalization module will read billing records using Python and Pandas.

Selected fields will be renamed into the common structure used by FinOpsFlow. The Provider field will be set to Azure so that records from different cloud providers can be identified.

The normalized output will be saved in Parquet format for further analysis.

## 4. Current Limitations

- The mapping is based on a representative Azure export schema.
- No real Azure billing export has been processed yet.
- Some fields may need adjustment depending on the export type and available columns.
- This is an initial FOCUS-aligned mapping, not complete FOCUS 1.0 compliance.

## 5. Next Steps

- Implement the Azure normalization module.
- Test it using a representative sample dataset.
- Compare the normalized Azure columns with AWS output.
- Add validation for missing values and cost fields.