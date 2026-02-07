import sys
from pathlib import Path
from src import run_full_etl


# 🔹 Fix Python path for src imports
sys.path.append(str(Path(__file__).parent))

# Now we can import our ETL runner
from src import run_full_etl

import streamlit as st
import pandas as pd
import pyarrow.parquet as pq

st.set_page_config(page_title="NYC Taxi ETL Dashboard", layout="wide")
st.title("🚕 NYC Taxi ETL Dashboard")

# 1️⃣ User input: Year-Month
year_month = st.text_input("Enter year-month (YYYY-MM)", "2024-01")

# 2️⃣ Run full ETL
if st.button("Run Full ETL"):
    with st.spinner("Running ETL... this may take a few minutes"):
        try:
            run_full_etl.run_full_etl(year_month)
            st.success("✅ ETL completed successfully!")

            # 3️⃣ Preview first 5 rows
            file_path = Path(f"data/yellow_tripdata_{year_month}.parquet")
            if file_path.exists():
                pf = pq.read_table(file_path)
                df = pf.to_pandas()
                st.subheader("Preview - First 5 Rows")
                st.dataframe(df.head())

                # 4️⃣ Show vendor counts
                st.subheader("Vendor Counts (Top 10)")
                vendor_counts = df.groupby("vendorid").size().sort_values(ascending=False)
                st.bar_chart(vendor_counts.head(10))

        except Exception as e:
            st.error(f"❌ ETL failed: {e}")

# 5️⃣ Optionally preview any Parquet file
st.markdown("---")
st.subheader("Preview any Parquet file")
uploaded_file = st.file_uploader("Upload a Parquet file", type=["parquet"])
if uploaded_file:
    pf = pq.read_table(uploaded_file)
    df = pf.to_pandas()
    st.dataframe(df.head())
