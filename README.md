NYC Taxi ETL
============

Overview
--------
This project runs a small ETL pipeline for NYC taxi Parquet data and loads it
into Postgres. It also includes a Streamlit dashboard to run the ETL and preview
results.

Current state (quick audit)
---------------------------
- `app.py` is the Streamlit UI that calls `src/run_full_etl.py`.
- `src/run_full_etl.py` orchestrates Docker Compose, schema setup, download,
  and load/verify steps.
- `scripts/load_and_verify.py` runs a pipeline and verifies counts in Postgres.
- `src/etl/pipeline.py` is empty, while `src/etl/transform.py` currently contains
  pipeline logic with incorrect self-imports.
- `scripts/download_data.py` does not download data yet; it currently loads and
  verifies data (duplicate of `load_and_verify.py`).
- `src/schema.sql` defines `vendor_id`, but the ETL currently groups by
  `vendorid` in code.
- `tests/` exists but is empty.

Quickstart (Docker)
-------------------
1) Build and start services
   - `docker compose up -d --build`

2) Run the Streamlit app
   - The Dockerfile starts Streamlit by default.
   - Open the app at `http://localhost:8501`.

3) Run a full ETL from the UI
   - Enter a year-month (e.g., `2024-01`) and click "Run Full ETL".

Local run (without Docker)
--------------------------
1) Create and activate a virtual environment.
2) Install dependencies:
   - `pip install -r requirements.txt`
3) Start Streamlit:
   - `streamlit run app.py`

Notes
-----
- The ETL expects a Postgres service reachable at hostname `db`.
- The default database settings match the Docker Compose file.

Folder structure
----------------
- `app.py`: Streamlit UI
- `src/run_full_etl.py`: Orchestrator
- `src/etl/`: ETL steps (extract/load/transform/pipeline)
- `scripts/`: Docker/DB-related helper scripts
- `data/`: Local Parquet storage
- `docker/`: Docker assets (if any)
