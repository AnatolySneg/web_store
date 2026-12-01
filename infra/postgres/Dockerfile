# syntax=docker/dockerfile:1
FROM postgres:18-trixie

# Extension packages; pg_stat_statements already ships with the base image
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        postgresql-18-postgis-3 \
        postgresql-18-postgis-3-scripts \
        postgresql-18-pgvector \
    && rm -rf /var/lib/apt/lists/*

# Scripts here run once, when the data directory is empty
COPY init-extensions.sql /docker-entrypoint-initdb.d/

CMD ["postgres", "-c", "shared_preload_libraries=pg_stat_statements"]

