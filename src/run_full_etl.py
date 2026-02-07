import sys
import subprocess
import time
from pathlib import Path

# Add the scripts folder to Python path
scripts_path = Path(__file__).parent.parent / "scripts"
sys.path.append(str(scripts_path))

import apply_schema_dynamic as apply_schema
import download_data
import load_and_verify


def wait_for_postgres(service_name="db"):
    print("Waiting for Postgres to be healthy...")
    while True:
        result = subprocess.run(
            ["docker", "compose", "ps", service_name],
            capture_output=True, text=True
        )
        if "healthy" in result.stdout:
            print("Postgres is ready!")
            break
        time.sleep(3)


def run_full_etl(year_month="2024-01"):
    # 1️⃣ Start Docker Compose
    print("Starting Docker Compose...")
    subprocess.run(["docker", "compose", "up", "-d", "--build"], check=True)

    # 2️⃣ Wait for Postgres
    wait_for_postgres()

    # 3️⃣ Apply schema
    print("\nApplying schema...")
    apply_schema.apply_schema()

    # 4️⃣ Download Parquet
    print(f"\nDownloading Parquet data for {year_month}...")
    file_path = download_data.download_data(year_month)

    # 5️⃣ Load & verify
    print(f"\nRunning ETL for {file_path}...")
    load_and_verify.load_and_verify(file_path)

    print("\n✅ ETL run complete!")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Run full NYC Taxi ETL")
    parser.add_argument("--year-month", type=str, default="2024-01")
    args = parser.parse_args()
    run_full_etl(args.year_month)
