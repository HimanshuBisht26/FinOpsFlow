
import duckdb
from pathlib import Path


def integrate_billing_telemetry():

    # Locate project directory
    project_root = Path(__file__).resolve().parents[2]

    # Input files
    aws_file = project_root / "data/processed/aws/focus_aws.parquet"
    azure_file = project_root / "data/processed/azure/focus_azure.parquet"
    telemetry_file = (
        project_root / "data/processed/telemetry/application_telemetry.parquet"
    )

    # Output file
    output_file = (
        project_root
        / "data/processed/integrated/cloud_cost_telemetry.parquet"
    )
    output_file.parent.mkdir(parents=True, exist_ok=True)

    # Connect to existing DuckDB database
    database_file = project_root / "data/processed/aws/finopsflow.duckdb"
    con = duckdb.connect(str(database_file))

    try:
        query = f"""
        WITH aws_daily AS (
            SELECT
                CAST(ChargePeriodStart AS DATE) AS Date,
                SUM(BilledCost) AS AWSCost
            FROM read_parquet('{aws_file.as_posix()}')
            GROUP BY 1
        ),

        azure_daily AS (
            SELECT
                CAST(ChargePeriodStart AS DATE) AS Date,
                SUM(BilledCost) AS AzureCost
            FROM read_parquet('{azure_file.as_posix()}')
            GROUP BY 1
        ),

        cloud_daily AS (
            SELECT
                COALESCE(a.Date, z.Date) AS Date,
                a.AWSCost,
                z.AzureCost
            FROM aws_daily a
            FULL OUTER JOIN azure_daily z
                ON a.Date = z.Date
        ),

        telemetry AS (
            SELECT
                CAST(Date AS DATE) AS Date,
                TotalActiveUsers,
                PremiumActiveUsers,
                StandardActiveUsers,
                TotalAPIRequests,
                PremiumAPIRequests,
                StandardAPIRequests
            FROM read_parquet('{telemetry_file.as_posix()}')
        )

        SELECT
            COALESCE(c.Date, t.Date) AS Date,
            c.AWSCost,
            c.AzureCost,
            CASE
                WHEN c.AWSCost IS NULL AND c.AzureCost IS NULL
                    THEN NULL
                ELSE COALESCE(c.AWSCost, 0)
                     + COALESCE(c.AzureCost, 0)
            END AS TotalCloudCost,
            t.TotalActiveUsers,
            t.PremiumActiveUsers,
            t.StandardActiveUsers,
            t.TotalAPIRequests,
            t.PremiumAPIRequests,
            t.StandardAPIRequests

        FROM cloud_daily c
        FULL OUTER JOIN telemetry t
            ON c.Date = t.Date

        ORDER BY Date
        """

        # Save integrated data as Parquet
        con.execute(
            f"COPY ({query}) TO '{output_file.as_posix()}' "
            "(FORMAT PARQUET)"
        )

        # Validate output
        result = con.execute(f"""
            SELECT
                COUNT(*),
                MIN(Date),
                MAX(Date),
                COUNT(TotalCloudCost),
                COUNT(TotalActiveUsers)
            FROM read_parquet('{output_file.as_posix()}')
        """).fetchone()

        print("========== INTEGRATION RESULTS ==========")
        print("Total records:", result[0])
        print("Start date:", result[1])
        print("End date:", result[2])
        print("Records with cloud costs:", result[3])
        print("Records with telemetry:", result[4])

        print("\nSample integrated data:")

        sample = con.execute(f"""
            SELECT *
            FROM read_parquet('{output_file.as_posix()}')
            ORDER BY Date
            LIMIT 10
        """).fetchdf()

        print(sample.to_string(index=False))
        
        print("\n========== DATA INTEGRITY CHECK ==========")
        checks = con.execute(f"""
            SELECT
                COUNT(*) AS TotalRecords,

                COUNT(*) FILTER (
                    WHERE AWSCost IS NOT NULL
                ) AS AWSRecords,

                COUNT(*) FILTER (
                    WHERE AzureCost IS NOT NULL
                ) AS AzureRecords,

                COUNT(*) FILTER (
                    WHERE TotalActiveUsers IS NOT NULL
                ) AS TelemetryRecords,

                COUNT(*) FILTER (
                    WHERE TotalCloudCost IS NOT NULL
                    AND TotalActiveUsers IS NOT NULL
                ) AS MatchingDates,

                SUM(AWSCost) AS TotalAWSCost,
                SUM(AzureCost) AS TotalAzureCost

            FROM read_parquet('{output_file.as_posix()}')
        """).fetchone()

        print("Total records:", checks[0])
        print("AWS records:", checks[1])
        print("Azure records:", checks[2])
        print("Telemetry records:", checks[3])
        print("Matching dates:", checks[4])
        print("Total AWS cost:", checks[5])
        print("Total Azure cost:", checks[6])

        print("\nSaved to:", output_file)

    finally:
        con.close()


if __name__ == "__main__":
    integrate_billing_telemetry()
