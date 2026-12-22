
import pandas as pd
from pathlib import Path


def convert_csv_to_parquet(csv_path, parquet_path):
    """Convert AWS billing CSV into a compressed Parquet file."""

    csv_path = Path(csv_path)
    parquet_path = Path(parquet_path)

    if not csv_path.exists():
        raise FileNotFoundError(f"CSV dataset not found: {csv_path}")

    parquet_path.parent.mkdir(parents=True, exist_ok=True)

    print("\n========== FINOPSFLOW DATA INGESTION ==========")

    # Read the complete CSV to infer consistent column types.
    df = pd.read_csv(csv_path, low_memory=False)

    print(f"CSV rows loaded: {len(df):,}")
    print(f"CSV columns loaded: {len(df.columns):,}")

    # Convert the complete dataset into one Parquet file.
    df.to_parquet(
        parquet_path,
        engine="pyarrow",
        index=False,
        compression="snappy"
    )

    print("\nINGESTION COMPLETED")
    print(f"Total rows processed: {len(df):,}")
    print(f"Output file: {parquet_path}")
    print(f"Parquet size: {parquet_path.stat().st_size / (1024 * 1024):.2f} MB")


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parents[2]

    csv_file = (
        project_root / "data" / "sample" / "aws"
        / "Dec2018-WorkshopCUR-00001.csv"
    )

    parquet_file = (
        project_root / "data" / "processed" / "aws"
        / "aws_billing.parquet"
    )

    convert_csv_to_parquet(csv_file, parquet_file)
