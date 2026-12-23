
import duckdb
from pathlib import Path


def create_database(parquet_path, database_path):
    """Create a DuckDB database and load AWS billing data."""

    parquet_path = Path(parquet_path)
    database_path = Path(database_path)

    if not parquet_path.exists():
        raise FileNotFoundError(
            f"Parquet file not found: {parquet_path}"
        )

    database_path.parent.mkdir(parents=True, exist_ok=True)

    print("\n========== FINOPSFLOW DATABASE SETUP ==========")

    connection = duckdb.connect(str(database_path))

    try:
        connection.execute("""
            CREATE OR REPLACE TABLE aws_billing AS
            SELECT *
            FROM read_parquet(?)
        """, [str(parquet_path)])

        result = connection.execute("""
            SELECT COUNT(*) FROM aws_billing
        """).fetchone()

        print(f"Rows loaded into DuckDB: {result[0]:,}")

        columns = connection.execute("""
            DESCRIBE aws_billing
        """).fetchall()

        print(f"Columns loaded into DuckDB: {len(columns)}")

        print("\nDATABASE SETUP COMPLETED")

    finally:
        connection.close()


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parents[2]

    parquet_file = (
        project_root
        / "data"
        / "processed"
        / "aws"
        / "aws_billing.parquet"
    )

    database_file = (
        project_root
        / "data"
        / "processed"
        / "aws"
        / "finopsflow.duckdb"
    )

    create_database(parquet_file, database_file)
