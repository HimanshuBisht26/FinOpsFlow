:::writing{variant="document" id="73182"}
# Azure Cost Management – Data Schema

## Data Source

Microsoft Azure Cost Management documentation:

https://learn.microsoft.com/en-us/azure/cost-management-billing/automate/understand-usage-details-fields

## Dataset Status

No Azure billing export is currently available because this project does not have access to an Azure billing account.

This document records the expected Azure billing fields based on Microsoft's documentation. It is not a real Azure billing dataset.

## Important Billing Fields

| Field | Description |
|---|---|
| Date | Usage or charge date |
| ResourceId | Azure resource identifier |
| MeterCategory | Service category |
| UsageQuantity | Usage quantity in older billing formats |
| Quantity | Quantity in newer billing formats |
| CostInBillingCurrency | Cost in billing currency |
| Currency | Billing currency, depending on export format |

## Planned Processing

1. Identify the billing format.
2. Inspect available columns.
3. Map source fields to the FinOpsFlow common schema.
4. Validate dates, quantities, currency and costs.
5. Preserve the original billing records.

## Limitations

- No actual Azure billing CSV is included yet.
- No Azure account-specific costs are available.
- Field availability varies by billing agreement and export format.
- Azure ingestion will be tested when a suitable sample becomes available.
:::