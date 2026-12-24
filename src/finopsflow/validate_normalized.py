import duckdb

connection = duckdb.connect(
    "data/processed/aws/finopsflow.duckdb",
    read_only=True
)

query = """
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT Provider) AS providers,
    ROUND(SUM(BilledCost), 2) AS total_billed_cost,
    ROUND(SUM(EffectiveCost), 2) AS total_effective_cost
FROM read_parquet('data/processed/aws/focus_aws.parquet')
"""

result = connection.execute(query).fetchone()

print("\n========== NORMALIZED DATA VALIDATION ==========")
print("Total rows:", result[0])
print("Number of providers:", result[1])
print("Total billed cost:", result[2])
print("Total effective cost:", result[3])

breakdown_query = """
SELECT
    line_item_line_item_type,
    COUNT(*) AS rows,
    ROUND(SUM(line_item_unblended_cost), 2) AS unblended_cost,
    ROUND(SUM(reservation_effective_cost), 2) AS reservation_effective_cost,
    ROUND(SUM(reservation_unused_recurring_fee), 2) AS unused_recurring_fee,
    ROUND(SUM(reservation_unused_amortized_upfront_fee_for_billing_period), 2)
        AS unused_upfront_fee
FROM aws_billing
GROUP BY line_item_line_item_type
ORDER BY line_item_line_item_type
"""

print("\n========== AWS COST BREAKDOWN ==========")

for row in connection.execute(breakdown_query).fetchall():
    print(row)

connection.close()