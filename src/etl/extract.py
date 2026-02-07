import pyarrow.parquet as pq
import pandas as pd
from pathlib import Path

def read_parquet(file_path: str) -> pd.DataFrame:
    """
    Reads any Parquet file and returns a Pandas DataFrame.
    Raises FileNotFoundError if file does not exist.
    """
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError(f"Parquet file not found: {file_path}")

    table = pq.read_table(file_path)
    return table.to_pandas()
