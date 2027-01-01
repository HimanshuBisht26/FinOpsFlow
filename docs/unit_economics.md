
# Unit Economics Engine

## Overview

The FinOpsFlow Unit Economics Engine calculates cloud spending relative to application usage. It combines integrated cloud billing data with application telemetry to measure the cost of serving users and API requests.

## Input Dataset

- File: `data/processed/integrated/cloud_cost_telemetry.parquet`
- Contains daily cloud costs and application telemetry.
- Includes AWS and Azure billing data alongside application usage metrics.

## Unit Economics Metrics

The engine calculates four metrics:

1. **Cost per Active User**
   - Total Cloud Cost / Total Active Users

2. **Cost per Premium User**
   - Total Cloud Cost / Premium Active Users

3. **Cost per Standard User**
   - Total Cloud Cost / Standard Active Users

4. **Cost per API Request**
   - Total Cloud Cost / Total API Requests

Zero or missing denominators are excluded to prevent invalid calculations.

## Results

The calculation produced one eligible record for December 1, 2026.

| Metric | Value |
|---|---:|
| Total Cloud Cost | $61.25 |
| Total Active Users | 5,047 |
| Premium Active Users | 1,030 |
| Standard Active Users | 4,017 |
| Total API Requests | 214,652 |
| Cost per Active User | $0.012136 |
| Cost per Premium User | $0.059466 |
| Cost per Standard User | $0.015248 |
| Cost per API Request | $0.000285 |

## Output

Generated file:

`data/processed/unit_economics/unit_economics.parquet`

The output contains the date, cloud cost, user counts, API request counts, and all four unit economics metrics.

## Data Limitations

- Only one date currently has both cloud billing and application telemetry.
- The AWS billing sample is from December 2018 and does not overlap with the 2026 telemetry period.
- The Azure billing sample is synthetic and contains six records.
- Application telemetry is also synthetic.

Therefore, the current result demonstrates the calculation pipeline rather than a reliable long-term cost trend.

## Conclusion

The Unit Economics Engine successfully calculates cloud cost per active user, premium user, standard user, and API request.

This provides the foundation for cost-efficiency analysis and the upcoming FinOpsFlow dashboard.
