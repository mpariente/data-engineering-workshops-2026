#!/usr/bin/env python
"""Ingest NYC Yellow Taxi data into PostgreSQL database."""

import pandas as pd
from sqlalchemy import create_engine
from tqdm.auto import tqdm

# Data source URL
DATA_URL = "https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/yellow_tripdata_2021-01.csv.gz"

# Column data types for the taxi data
DTYPE = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64",
}

# Date columns to parse
PARSE_DATES = ["tpep_pickup_datetime", "tpep_dropoff_datetime"]


def ingest_data(
    url: str,
    db_url: str = "postgresql://root:root@localhost:5432/ny_taxi",
    table_name: str = "yellow_taxi_data",
    chunksize: int = 100_000,
) -> None:
    """Ingest taxi data from CSV into PostgreSQL database.

    Args:
        url: URL to the CSV data file.
        db_url: PostgreSQL connection string.
        table_name: Name of the target table.
        chunksize: Number of rows per chunk.
    """
    engine = create_engine(db_url)

    df_iter = pd.read_csv(
        url,
        dtype=DTYPE,
        parse_dates=PARSE_DATES,
        iterator=True,
        chunksize=chunksize,
    )

    first = True
    for df_chunk in tqdm(df_iter):
        if first:
            # Create table schema (no data)
            df_chunk.head(0).to_sql(
                name=table_name,
                con=engine,
                if_exists="replace",
            )
            first = False
            print("Table created")

        # Insert chunk
        df_chunk.to_sql(
            name=table_name,
            con=engine,
            if_exists="append",
        )
        print(f"Inserted: {len(df_chunk)} rows")


if __name__ == "__main__":
    ingest_data(DATA_URL)




