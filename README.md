
# FinOpsFlow

## Cloud Cost Intelligence & Unit Economics Engine

FinOpsFlow is a cloud cost intelligence project designed
to analyze and understand cloud spending across different
cloud providers.

The project focuses on AWS and Microsoft Azure billing
data.

## Problem Statement

Cloud providers generate billing data in different
formats. This makes it difficult for organizations to
compare costs, understand spending patterns, and identify
cloud cost inefficiencies.

FinOpsFlow aims to solve this problem by building a
standardized cloud cost analytics pipeline.

## Project Objectives

- Ingest AWS and Azure billing data.
- Process raw cloud billing files.
- Convert CSV billing data into Parquet format.
- Store and analyze data using DuckDB.
- Normalize billing data using FOCUS 1.0 core fields.
- Build analytical SQL models.
- Identify cloud spending patterns and anomalies.

## Technology Stack

- Python
- DuckDB
- Apache Arrow
- Parquet
- SQL
- dbt
- FOCUS 1.0
- Git and GitHub

## Development Roadmap

### Week 1: Data Engineering Foundation

- Project initialization
- Cloud billing dataset selection
- Raw billing data discovery
- CSV to Parquet conversion
- DuckDB warehouse setup

### Week 2: Data Standardization

- AWS and Azure billing normalization
- FOCUS 1.0 core schema mapping
- Data quality validation
- dbt transformations
- Cloud cost analytics

## Current Progress

Day 1: Project structure initialized.

## Project Status

Under Development
