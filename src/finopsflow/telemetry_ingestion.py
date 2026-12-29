import pandas as pd
import numpy as np
from pathlib import Path


def generate_telemetry(days=31):

    np.random.seed(42)

    dates = pd.date_range(
        start="2026-11-01",
        periods=days,
        freq="D"
    )

    records = []

    for date in dates:

        premium_users = np.random.randint(800, 1200)
        standard_users = np.random.randint(3000, 5000)

        premium_api_requests = premium_users * np.random.randint(80, 120)
        standard_api_requests = standard_users * np.random.randint(20, 50)

        total_users = premium_users + standard_users
        total_api_requests = (
            premium_api_requests + standard_api_requests
        )

        records.append({
            "Date": date,
            "TotalActiveUsers": total_users,
            "PremiumActiveUsers": premium_users,
            "StandardActiveUsers": standard_users,
            "TotalAPIRequests": total_api_requests,
            "PremiumAPIRequests": premium_api_requests,
            "StandardAPIRequests": standard_api_requests
        })

    return pd.DataFrame(records)


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parents[2]

    output_dir = project_root / "data" / "raw" / "telemetry"
    output_dir.mkdir(parents=True, exist_ok=True)

    telemetry = generate_telemetry()

    output_file = output_dir / "application_telemetry.csv"

    telemetry.to_csv(output_file, index=False)

    print("Application telemetry generated successfully!")
    print(f"Total records: {len(telemetry)}")
    print(f"Saved to: {output_file}")

    print("\nSample telemetry data:")
    print(telemetry.head())

    print("\nDataset summary:")
    print(telemetry.describe())