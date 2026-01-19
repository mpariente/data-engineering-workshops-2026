docker run -it --rm \
    --network=pgnetwork \
    -e POSTGRES_USER="root" \
    -e POSTGRES_PASSWORD="root" \
    -e POSTGRES_DB="ny_taxi" \
    -v ny_taxi_postgres_data:/var/lib/postgresql \
    -p 5432:5432 \
    --name pgdatabase \
    postgres:18

docker run -it \
  -e PGADMIN_DEFAULT_EMAIL="admin@admin.com" \
  -e PGADMIN_DEFAULT_PASSWORD="root" \
  -v pgadmin_data:/var/lib/pgadmin \
  -p 8085:80 \
  --network=pgnetwork \
  --name pgadmin \
  dpage/pgadmin4


docker run -it --rm \
    --network=pipeline_default \
    taxi_ingest:v001 \
    --pg-user=root \
    --pg-pass=root \
    --pg-host=pgdatabase \
    --pg-port=5432 \
    --pg-db=ny_taxi \
    --target-table=yellow_taxi_trips3 \
    --year=2025 \
    --month=11 \
    --chunksize=100000


docker run -it --rm \
    --network=pipeline_default \
    taxi_ingest_from_parquet:v001 \
    --pg-user=root \
    --pg-pass=root \
    --pg-host=pgdatabase \
    --pg-port=5432 \
    --pg-db=ny_taxi \
    --url=https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2025-11.parquet \
    --target-table=yellow_taxi_trips2025 \
    --chunksize=100000