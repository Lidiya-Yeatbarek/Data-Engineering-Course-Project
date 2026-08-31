# Weather Data Engineering Project

## Overview

This project is an end-to-end data engineering pipeline that collects weather data from an API, transforms the data, loads it into a DuckDB data warehouse, and prepares it for analytics using dbt.

The project uses **Python, DuckDB, Kestra, dbt, and a dashboard** to demonstrate the main concepts of a modern data engineering workflow.

## Architecture

```text
Weather API
     │
     ▼
┌─────────────┐
│  Ingestion  │
│   Python    │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│Transformation│
│   Python    │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   DuckDB    │
│  Warehouse  │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│     dbt     │
│  Analytics  │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Dashboard  │
│   Charts    │
└─────────────┘

          ▲
          │
       Kestra
    Orchestration
```

## Technologies

* **Python** — data ingestion and transformation
* **DuckDB** — analytical data warehouse
* **Kestra** — workflow orchestration
* **dbt** — data transformation and analytics modeling
* **Git & GitHub** — version control
* **Dashboard** — weather data visualization
* **YAML** — pipeline configuration

## Project Structure

```text
Data-Engineering-Course-Project/
│
├── dashboard/
│   └── app.py
│
├── ingestion/
│   ├── ingest.py
│   └── transform.py
│
├── dbt/
│   ├── kestra/
│   │   └── profiles.yml
│   │
│   └── weather_project/
│       ├── dbt_project.yml
│       ├── models/
│       │   └── daily_weather.sql
│       ├── analyses/
│       ├── macros/
│       ├── seeds/
│       ├── snapshots/
│       └── tests/
│
├── pipeline/
│   └── weather_pipeline.yml
│
├── warehouse/
│
├── load_warehouse.py
│
├── docker-compose.yml
│
├── requirements.txt
│
└── README.md
```

## Pipeline

The pipeline is orchestrated with Kestra.

### 1. Ingestion

The Python ingestion script retrieves weather data from the weather API.

### 2. Transformation

The raw data is cleaned and transformed using Python and pandas.

### 3. Warehouse Loading

The transformed data is loaded into a DuckDB database.

### 4. dbt

dbt is used to create analytical models from the warehouse data.

The main model currently includes:

```text
daily_weather
```

### 5. Dashboard

The dashboard presents the processed weather data through visualizations and charts.

## Running the Project

### Start the environment

```bash
docker compose up -d
```

### Check Kestra

Open:

```text
http://localhost:8080
```

### Run the pipeline

Execute:

```text
weather_pipeline
```

in Kestra.

The pipeline executes:

```text
ingest
   ↓
transform
   ↓
load_warehouse
   ↓
dbt
```

## Current Status

| Component                    | Status         |
| ---------------------------- | -------------- |
| Python ingestion             | ✅ Working      |
| Data transformation          | ✅ Working      |
| DuckDB warehouse             | ✅ Working      |
| Kestra orchestration         | ✅ Working      |
| Dashboard                    | ✅ Added        |
| dbt project                  | ✅ Created      |
| dbt execution through Kestra | 🔧 In progress |

## Learning Objectives

This project is designed to practice the core concepts of data engineering:

* Data ingestion
* Data transformation
* Data warehouse
* ETL / ELT
* Batch processing
* Workflow orchestration
* SQL
* Python
* YAML
* dbt
* Data visualization
* Git and GitHub
* Docker

## Future Improvements

* Fix and complete dbt execution through Kestra
* Add more dbt models
* Add data quality tests
* Add pipeline scheduling
* Improve dashboard visualizations
* Add cloud storage
* Add a cloud data warehouse
* Add monitoring and logging
