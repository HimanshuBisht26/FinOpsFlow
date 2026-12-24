
import duckdb

database_path = "data/processed/aws/finopsflow.duckdb"

connection = duckdb.connect(database_path, read_only=True)

query = """
SELECT
    reservation_recurring_fee_for_usage,
    reservation_amortized_upfront_fee_for_billing_period,
    reservation_unused_recurring_fee,
    reservation_unused_amortized_upfront_fee_for_billing_period
FROM aws_billing
WHERE line_item_line_item_type = 'RIFee'
"""

results = connection.execute(query).fetchall()

print("\n========== RESERVATION FEE DETAILS ==========")

for row in results:
    print(row)

connection.close()
