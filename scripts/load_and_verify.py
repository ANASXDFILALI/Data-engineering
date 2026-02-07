import pyarrow.parquet as pq
import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

def load_and_verify(file_path: str):
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    # 1️⃣ Inspect Parquet metadata
    pf = pq.ParquetFile(file_path)
    print("=== Parquet Metadata ===")
    print("Row groups:", pf.num_row_groups)
    print("Total rows:", pf.metadata.num_rows)
    print("Columns:", pf.schema.names)

    # 2️⃣ Show first 5 rows
    print("\n=== First 5 Rows ===")
    df_preview = pq.read_table(file_path).to_pandas()
    print(df_preview.head())

    # 3️⃣ Ask user for confirmation to load full dataset
    proceed = input("\nProceed with full load into 'rides'? (y/n): ")
    if proceed.lower() != "y":
        print("Aborting full load.")
        return

    # 4️⃣ Load full ETL
    print("\nStarting ETL pipeline...")
    # If you have a pipeline.py function:
    from src.etl.pipeline import run_pipeline
    run_pipeline(str(file_path))

    # 5️⃣ Verify Postgres counts
    engine = create_engine("postgresql+psycopg2://postgres:postgres@db:5432/nyc_taxi")
    with engine.connect() as conn:
        count = conn.execute("SELECT COUNT(*) FROM rides").fetchone()[0]
        print(f"\nTotal rows in rides table: {count}")
        vendor_counts = conn.execute(
            "SELECT vendorid, COUNT(*) FROM rides GROUP BY vendorid ORDER BY 2 DESC LIMIT 10"
        ).fetchall()
        print("Vendor counts (top 10):")
        for vendor, c in vendor_counts:
            print(f"Vendor {vendor}: {c}")
