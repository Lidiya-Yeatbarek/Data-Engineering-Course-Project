FROM python:3.12-slim

RUN pip install --no-cache-dir pandas requests duckdb dbt-duckdb

WORKDIR /project
