from pathlib import Path

import duckdb


PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "integrated"
    / "cloud_cost_telemetry.parquet"
)

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed" / "unit_economics"
OUTPUT_FILE = OUTPUT_DIR / "unit_economics.parquet"


def calculate_unit_economics():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    con = duckdb.connect()

    query = f"""
        SELECT
            Date,
            TotalCloudCost,
            TotalActiveUsers,
            PremiumActiveUsers,
            StandardActiveUsers,
            TotalAPIRequests,

            CAST(TotalCloudCost AS DOUBLE)
                / NULLIF(TotalActiveUsers, 0)
                AS CostPerActiveUser,

            CAST(TotalCloudCost AS DOUBLE)
                / NULLIF(PremiumActiveUsers, 0)
                AS CostPerPremiumUser,

            CAST(TotalCloudCost AS DOUBLE)
                / NULLIF(StandardActiveUsers, 0)
                AS CostPerStandardUser,

            CAST(TotalCloudCost AS DOUBLE)
                / NULLIF(TotalAPIRequests, 0)
                AS CostPerAPIRequest

        FROM read_parquet('{INPUT_FILE.as_posix()}')

        WHERE TotalCloudCost IS NOT NULL
          AND TotalActiveUsers > 0
          AND PremiumActiveUsers > 0
          AND StandardActiveUsers > 0
          AND TotalAPIRequests > 0
    """

    con.execute(f"""
        COPY ({query})
        TO '{OUTPUT_FILE.as_posix()}'
        (FORMAT PARQUET)
    """)

    result = con.execute(
        f"SELECT * FROM read_parquet('{OUTPUT_FILE.as_posix()}')"
    ).df()

    print("\nUnit Economics Calculation Completed")
    print("------------------------------------")
    print(result.to_string(index=False))
    print(f"\nTotal eligible records: {len(result)}")
    print(f"Output saved to: {OUTPUT_FILE}")

    con.close()


if __name__ == "__main__":
    calculate_unit_economics()