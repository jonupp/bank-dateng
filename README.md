# Banking Data Engineering

This project is a compact portfolio demonstration of a modern analytics engineering workflow applied to simplified retail banking data. It combines **dbt** for data transformations, **DuckDB** as a lightweight analytical database, and **Streamlit** for interactive visualization.

The goal is to model core banking entities and transform raw structured data into analytics-ready outputs using a clean, modular pipeline.

![Dashboard Screenshot](./img/dashboard_screenshot.png)

## What This Project Demonstrates

- Relational data modeling
- Transformations using dbt
- Reproducible local analytics with DuckDB
- Analytical data exposure through Streamlit

## Data Model
The data model can be seen below
![Database Schema](./img/db_schema.png)

## Running
The simulated data warehouse uses DuckDB and the transformations are implemented with dbt. Before running the dashboard, the warehouse must be populated and the models must be built.
1. cd `./bank_dateng`
2. uv run python `./seeds/gen_seeding_files.py`
3. uv run dbt seed
4. uv run dbt run

Then, the Streamlit webpage can be started:
1. cd `./` 
2. uv run streamlit run `streamlit/app.py`

Now the dashboard is available at http://localhost:8501.