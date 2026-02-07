Enhancement Proposal: Reliable Data Download + Incremental Loads
================================================================

Problem
-------
The current pipeline does not actually download NYC taxi data.
It also loads full datasets every run, which is slow and duplicates
data if run multiple times.

Proposal
--------
Add a real download step plus an incremental load strategy.

Scope
-----
1) Implement `scripts/download_data.py` to:
   - Fetch monthly Parquet data from the NYC TLC public bucket.
   - Store in `data/` with a predictable filename.
   - Skip download if the file already exists (or add a `--force` flag).

2) Add an incremental load path:
   - Create a staging table.
   - Load Parquet into staging.
   - Upsert into `rides` based on a composite key
     (vendor + pickup/dropoff timestamps + trip distance).

3) Update `src/schema.sql` to:
   - Match actual column names used in the Parquet files.
   - Add a primary key or unique index to support upsert.

Why this helps
-------------
- Makes the "download" step real and reproducible.
- Prevents duplicate loads when rerunning a month.
- Enables faster iteration and reruns for the dashboard.

Acceptance criteria
-------------------
- Running the ETL twice for the same month does not increase row counts.
- The data file is downloaded once and reused locally.
- Schema and ETL columns align without manual edits.
