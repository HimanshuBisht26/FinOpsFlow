
import duckdb
from pathlib import Path


def run_billing_analytics(database_path):
    """Run SQL analytics on AWS billing data."""

    database_path = Path(database_path)

    if not database_path.exists():
        raise FileNotFoundError(
            f"DuckDB database not found: {database_path}"
        )

    print("\n========== FINOPSFLOW BILLING ANALYTICS ==========")

    connection = duckdb.connect(str(database_path), read_only=True)

    try:
        # 1. Calculate total AWS spending
        total_cost = connection.execute("""
            SELECT ROUND(SUM(line_item_unblended_cost), 2)
            FROM aws_billing
        """).fetchone()[0]

        print(f"\n1. TOTAL AWS COST: ${total_cost:,.2f}")

        # 2. Calculate cost by AWS service
        service_costs = connection.execute("""
            SELECT
                line_item_product_code,
                ROUND(SUM(line_item_unblended_cost), 2) AS total_cost
            FROM aws_billing
            GROUP BY line_item_product_code
            ORDER BY total_cost DESC
        """).fetchall()

        print("\n2. COST BY AWS SERVICE")

        for service, cost in service_costs:
            print(f"{service}: ${cost:,.2f}")

        # 3. Calculate daily AWS spending
        daily_costs = connection.execute("""
            SELECT
                CAST(line_item_usage_start_date AS DATE) AS usage_date,
                ROUND(SUM(line_item_unblended_cost), 2) AS daily_cost
            FROM aws_billing
            GROUP BY usage_date
            ORDER BY usage_date
        """).fetchall()

        print("\n3. DAILY AWS COST (FIRST 10 DAYS)")

        for usage_date, cost in daily_costs[:10]:
            print(f"{usage_date}: ${cost:,.2f}")

        print("\n========== ANALYTICS COMPLETED ==========")

    finally:
        connection.close()


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parents[2]

    database_file = (
        project_root
        / "data"
        / "processed"
        / "aws"
        / "finopsflow.duckdb"
    )

    run_billing_analytics(database_file)
