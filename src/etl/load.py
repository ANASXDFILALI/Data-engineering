import psycopg2
from io import StringIO
import pandas as pd
import os

def load_dataframe(df: pd.DataFrame, table_name: str = "rides"):
    """
    Bulk load DataFrame into Postgres using COPY.
    - Reads DB credentials from environment variables if available
    """
    host = os.environ.get("POSTGRES_HOST", "db")
    dbname = os.environ.get("POSTGRES_DB", "nyc_taxi")
    user = os.environ.get("POSTGRES_USER", "postgres")
    password = os.environ.get("POSTGRES_PASSWORD", "postgres")

    conn = psycopg2.connect(
        host=host,
        dbname=dbname,
        user=user,
        password=password
    )
    cursor = conn.cursor()

    # Use CSV in-memory buffer for fast bulk insert
    buffer = StringIO()
    df.to_csv(buffer, index=False, header=False)
    buffer.seek(0)

    columns = ', '.join(df.columns)
    cursor.copy_expert(
        f"COPY {table_name} ({columns}) FROM STDIN WITH CSV",
        buffer
    )

    conn.commit()
    cursor.close()
    conn.close()
