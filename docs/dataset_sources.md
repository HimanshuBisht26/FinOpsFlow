# FinOpsFlow – Dataset Sources

## 1. AWS Cost and Usage Report (CUR)

**Dataset:** Dec2018-WorkshopCUR-00001.csv

**Source:** AWS Well-Architected Labs – Cost and Usage Analysis Workshop

**Source URL:**  
https://github.com/awslabs/aws-well-architected-labs/blob/main/static/Cost/200_4_Cost_and_Usage_Analysis/Code/Dec2018-WorkshopCUR-00001.csv.zip

**Dataset location:** `data/sample/aws/`

### Dataset Profile

| Attribute | Value |
|---|---|
| Billing period | December 2018 |
| Records | 91,264 |
| Columns | 127 |
| AWS services | 16 |
| Currency | USD |
| Missing unblended cost values | 0 |

### Important Billing Fields

- `line_item_usage_start_date`
- `line_item_product_code`
- `line_item_usage_amount`
- `line_item_unblended_cost`
- `line_item_currency_code`
- `product_region`
- `line_item_line_item_type`

### Initial Cost Analysis

| AWS Service | Unblended Cost (USD) |
|---|---:|
| Amazon EC2 | 364.69 |
| Amazon QuickSight | 40.58 |
| AWS Config | 2.11 |
| Amazon GuardDuty | 0.49 |
| Amazon S3 | 0.27 |
| Amazon RDS | 0.22 |

Total unblended cost across all services: **$408.36**

### Data Limitations

- This is a historical December 2018 workshop dataset.
- It is not a live billing export from a personal AWS account.
- Its costs should not be interpreted as current AWS pricing.
- The dataset will be used to develop and test the FinOpsFlow ingestion and analytics pipeline.

### Validation Status

- CSV successfully loaded using Pandas.
- Column count verified.
- Record count verified.
- Currency values inspected.
- Missing unblended cost values checked.
- AWS service-level cost aggregation completed.