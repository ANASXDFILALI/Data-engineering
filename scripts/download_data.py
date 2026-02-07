import pyarrow.parquet as pq
import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

def load_and_verify(file_path: str):
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    # Inspect metadata
    pf = pq.ParquetFile(file_path)
    print(f"Row groups: {pf.num_row_groups}, rows: {pf.metadata.num_rows}")
    print(f"Columns: {pf.schema.names}")

    # Load table into pandas
    df = pq.read_table(file_path).to_pandas()

    # Connect to Postgres
    engine = create_engine("postgresql+psycopg2://postgres:postgres@db:5432/nyc_taxi")

    # Upsert into rides table
    df.to_sql("rides", engine, if_exists="append", index=False)
    print("Data loaded into Postgres.")

    # Verification
    print("First 5 rows:")
    print(df.head())
    vendor_counts = df.groupby("vendorid").size().sort_values(ascending=False)
    print("Vendor counts:")
    print(vendor_counts)
