### Question 3 to 6

Build a new docker image that can consume parquet files and ingest them into Postgres.
```
docker build -t taxi_ingest_parquet:v001 .
```

Run the same Docker compose to launch Postgres and pgAdmin.
```
docker-compose up 
```

Use the following command to ingest data from a parquet file into Postgres.
```
docker run -it --rm \
    --network=pipeline_default \
    taxi_ingest_parquet:v001 \
    --pg-user=root \
    --pg-pass=root \
    --pg-host=pgdatabase \
    --pg-port=5432 \
    --pg-db=ny_taxi \
    --url=https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2025-11.parquet \
    --target-table=yellow_taxi_trips2025 \
    --chunksize=100000
```

### Question 3 
Run 
```
SELECT COUNT(*) AS trips_le_1_mile_nov_2025
FROM public.yellow_taxi_trips2025
WHERE lpep_pickup_datetime >= TIMESTAMP '2025-11-01'
  AND lpep_pickup_datetime <  TIMESTAMP '2025-12-01'
  AND trip_distance <= 1;
```
The result is 8007


### Question 4

```
SELECT
  DATE(lpep_pickup_datetime) AS pickup_day,
  MAX(trip_distance) AS max_trip_distance_under_100
FROM public.yellow_taxi_trips2025
WHERE trip_distance < 100
GROUP BY DATE(lpep_pickup_datetime)
ORDER BY max_trip_distance_under_100 DESC
LIMIT 1;
```

The answer is 2025-11-14 (distance of 88.03 miles)

### Question 5

```
SELECT
    t."PULocationID" AS pickup_zone_id,
    SUM(t.total_amount) AS total_amount_sum
FROM public.yellow_taxi_trips2025 AS t
WHERE DATE(lpep_pickup_datetime) = DATE '2025-11-18'
GROUP BY t."PULocationID"
ORDER BY total_amount_sum DESC
LIMIT 1;
```

The answer is 74, which is "East Harlem North" in the taxi zone lookup table.

### Question 6

```
SELECT
    "DOLocationID" AS dropoff_zone_id,
    MAX(tip_amount) AS largest_tip
FROM public.yellow_taxi_trips2025
WHERE "PULocationID" = 74
  AND lpep_pickup_datetime >= TIMESTAMP '2025-11-01'
  AND lpep_pickup_datetime <  TIMESTAMP '2025-12-01'
GROUP BY "DOLocationID"
ORDER BY largest_tip DESC
LIMIT 1;
```

Which gives 263 = Yorkville West