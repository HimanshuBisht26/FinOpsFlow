# Application Telemetry Ingestion

## Objective
Develop an application telemetry ingestion pipeline to capture daily user activity and API consumption for FinOpsFlow.

## Dataset
Generated 31 days of synthetic application telemetry from November 1 to December 1, 2026.

### Columns
- Date
- TotalActiveUsers
- PremiumActiveUsers
- StandardActiveUsers
- TotalAPIRequests
- PremiumAPIRequests
- StandardAPIRequests

## Processing
1. Generated raw telemetry using Python and NumPy.
2. Stored the original dataset as CSV.
3. Validated required columns and missing values.
4. Checked duplicate dates and negative values.
5. Verified user and API request totals.
6. Converted validated data into Parquet using Pandas.

## Results

| Metric | Result |
|---|---:|
| Daily records | 31 |
| Average daily active users | 4,939.55 |
| Average premium users | 985.65 |
| Average standard users | 3,953.90 |
| Average daily API requests | 228,670.81 |
| Total API requests | 7,088,795 |
| Validation errors | 0 |

## Output Files
- `data/raw/telemetry/application_telemetry.csv`
- `data/processed/telemetry/application_telemetry.parquet`

## Conclusion
The application telemetry ingestion and validation pipeline is working successfully. The processed dataset will support integration with cloud billing data and calculation of cost per active user and cost per premium user in subsequent project stages.

**Note:** The dataset is synthetic and intended for project prototyping.