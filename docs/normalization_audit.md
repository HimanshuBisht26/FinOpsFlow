# AWS FOCUS Normalization Audit

## 1. Purpose

This audit records the validation checks performed after converting the AWS billing data into a FOCUS-aligned structure.

The goal is to check whether the normalized output preserves the source records, contains usable cost information, and can be queried for further analysis.

## 2. Dataset Overview

- Source records: 91,264
- Normalized records: 91,264
- Source format: AWS CUR-style CSV
- Output format: Parquet
- Billing currency: USD
- Billing period: December 2018
- Normalized columns: 14

The normalized output contains the same number of records as the source dataset.

## 3. Data Quality Checks

The following checks were performed using DuckDB:

| Validation | Result |
|---|---:|
| Missing billing account IDs | 0 |
| Missing currency values | 0 |
| Missing usage start dates | 0 |
| Missing usage end dates | 0 |
| Invalid date ranges | 0 |
| Missing BilledCost values | 0 |
| Missing EffectiveCost values | 0 |
| Exact duplicate rows | 0 |
| Negative BilledCost records | 0 |
| Negative EffectiveCost records | 0 |

Repeated line item IDs were also investigated. A repeated ID was not automatically treated as a duplicate because the records represented different hourly usage intervals.

## 4. Charge Classification

The normalized dataset contains:

| ChargeCategory | Records |
|---|---:|
| Usage | 91,255 |
| Purchase | 9 |
| Total | 91,264 |

The current mapping classifies RIFee records as Purchase and the remaining records as Usage. This is a simplified classification for the current prototype.

## 5. Cost Summary

| Metric | Total |
|---|---:|
| BilledCost | $408.38 |
| EffectiveCost | $539.85 |

The EffectiveCost calculation uses reservation-related fields for DiscountedUsage and RIFee records.

These figures are based on the available sample data and the current mapping assumptions. They have not been reconciled against an original AWS invoice.

## 6. Additional Observations

- 18,300 records have no ResourceId.
- Missing resource IDs are not automatically considered invalid because some cloud charges may be associated with shared or account-level usage.
- All source records use USD.
- The normalized Parquet file retains all 91,264 source records.

## 7. DuckDB Performance Benchmark

Initial query measurements were collected on the local development environment.

| Query | Execution time |
|---|---:|
| Initial Parquet aggregation | 54.5839 seconds |
| Matching DuckDB database aggregation | 58.7951 seconds |

Both matching queries returned the same totals:

- BilledCost: $408.375992
- EffectiveCost: $539.849967

The Parquet query was approximately 7.2% faster in this initial comparison.

These are preliminary single-run measurements, not a controlled benchmark. Hardware, caching, query planning and file access can affect execution time. Further repeated testing is required before drawing a firm performance conclusion.

## 8. Current Limitations

- The current output is a partial FOCUS-aligned prototype, not a claim of complete FOCUS specification compliance.
- Some standard FOCUS fields are not yet implemented.
- BilledCost is provisionally mapped from AWS unblended cost.
- Reservation cost allocation requires further review before production use.
- Azure data is currently represented by a small synthetic sample.

## 9. Conclusion

The AWS normalization pipeline successfully generated a 14-column Parquet dataset containing all 91,264 source records.

The initial audit found no exact duplicate rows or missing values in the key fields checked. Cost totals were consistent between the database calculation and the normalized Parquet output.

The current implementation provides a useful foundation for multi-cloud cost analysis, with additional mapping validation and performance testing still required.