import sys
from extract import read_parquet
from transform import clean_data
from load import load_dataframe

def run_pipeline(file_path: str):
    print(f"Reading Parquet: {file_path}")
    df = read_parquet(file_path)
    print(f"Loaded {len(df)} rows.")

    df = clean_data(df)
    print(f"After cleaning: {len(df)} rows.")

    load_dataframe(df)
    print(f"Successfully loaded into Postgres table.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pipeline.py <path_to_parquet>")
        sys.exit(1)

    file_path = sys.argv[1]
    run_pipeline(file_path)
