import psycopg2
from pathlib import Path

def apply_schema():
    schema_file = Path("src/schema.sql")
    if not schema_file.exists():
        raise FileNotFoundError(f"Schema file not found: {schema_file}")

    conn = psycopg2.connect(
        dbname="nyc_taxi",
        user="postgres",
        password="postgres",
        host="db",  # Docker service name
        port=5432
    )
    cur = conn.cursor()

    sql = schema_file.read_text()
    cur.execute(sql)
    conn.commit()
    cur.close()
    conn.close()
    print("Schema applied successfully.")
