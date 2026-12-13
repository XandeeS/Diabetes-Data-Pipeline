# Pima Indians Diabetes ETL & EDA Pipeline

End-to-end data engineering pipeline for cleaning, ingesting, and exploring the Pima Indians Diabetes dataset using Python, MongoDB, and Docker Compose.

## Overview

This project covers the full data preparation and exploration workflow on a dirty version of the Pima Indians Diabetes dataset (sourced from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/Pima+Indians+Diabetes)):

- **Data Cleaning (`scripts/clean.py`)**: Standardizes and cleans raw records (`diabetes-dirty.csv`) into a clean dataset (`diabetes-clean.csv`).
- **Database Ingestion (`scripts/ingest.py`)**: Loads cleaned data into a MongoDB instance configured via environment variables.
- **Exploratory Data Analysis (`scripts/EDA.py`)**: Generates exploratory charts saved under `eda_plots/` to examine distributions, correlations, and target outcomes.
- **Containerization (`docker-compose.yml`)**: Runs MongoDB 8 (`diabetes_mongodb`) with persistent storage (`mongo_data`) and configurable port/credentials through a local `.env` file.

## Project Structure

```text
├── docker-compose.yml          # MongoDB 8 service and persistent volume configuration
├── .gitignore                  # Ignores local environment variables (.env) and data/
├── scripts/
│   ├── clean.py                # Data cleaning script
│   ├── ingest.py               # MongoDB ingestion script
│   └── EDA.py                  # Exploratory data analysis and chart generation
└── eda_plots/
    ├── age_distribution.png
    ├── bmi_category.png
    ├── correlation_heatmap.png
    ├── glucose_by_outcome.png
    └── outcome_distribution.png
