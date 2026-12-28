# Brazilian E-Commerce Data Pipeline

An end-to-end data engineering portfolio project built using the Brazilian E-Commerce Public Dataset by Olist.

This project demonstrates how to build a local analytical data pipeline, from raw data ingestion and transformation to data quality validation and workflow orchestration.

## Project Overview

The goal of this project is to transform raw e-commerce datasets into structured analytical data marts through a reliable and orchestrated data pipeline.

The project focuses on practical data engineering concepts, including:

- Automated data ingestion
- Data warehouse fundamentals
- SQL transformations and dimensional modeling
- Data quality validation
- Workflow orchestration
- Failure handling and pipeline reliability

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Data ingestion and validation |
| DuckDB | Local analytical data warehouse |
| dbt Core | Data transformation and modeling |
| Apache Airflow | Workflow orchestration |
| SQL | Data transformation and quality testing |
| Git & GitHub | Version control |

## Architecture

```text
                 Olist CSV Dataset
                         |
                         v
                 Python Ingestion
                         |
                         v
                  DuckDB Raw Layer
                         |
                         v
              Data Quality Validation
                         |
                         v
                 dbt Transformation
                         |
                         v
              Staging / Intermediate
                         |
                         v
                  Analytical Marts
                         |
                         v
                BI & Business Analytics
```

Apache Airflow orchestrates the pipeline execution and manages task dependencies, retries, and execution monitoring.

### Orchestration Workflow

```text
       Apache Airflow DAG
                |
                v
         Data Ingestion
                |
                v
        Data Validation
                |
                v
       dbt Transformation
                |
                v
             Success
```

## Project Progress

### Week 1 — Data Ingestion

**Status: Completed**

Implemented:
- Automated discovery of CSV source files.
- Dynamic ingestion of 9 datasets into DuckDB.
- Raw schema initialization.
- Full-refresh ingestion using `CREATE OR REPLACE TABLE`.
- Ingestion audit logging.
- Raw table row-count validation.
- Re-ingestion consistency testing.

**Initial ingestion results:**

| Dataset | Rows |
|---|---:|
| Customers | 99,441 |
| Geolocation | 1,000,163 |
| Order Items | 112,650 |
| Order Payments | 103,886 |
| Order Reviews | 99,224 |
| Orders | 99,441 |
| Products | 32,951 |
| Sellers | 3,095 |
| Product Category Translation | 71 |

Approximately 1.56 million rows across 9 datasets.

### Week 2 — dbt Transformations & Dimensional Modeling

**Status: Completed**

Implemented:
- Initialized dbt Core with DuckDB adapter.
- Configured dbt model layers and materializations.
- Defined source references for raw datasets.
- Built staging and intermediate transformation models.
- Developed analytical mart models.
- Implemented fact and dimension models.
- Applied SQL transformations, joins, and derived business metrics.
- Configured dbt data tests.

**Fact Table: `fct_order_items`**

| Metric | Result |
|---|---:|
| Total rows | 112,650 |
| Unique order items | 112,650 |
| Duplicate records | 0 |
| NULL order IDs | 0 |
| NULL order item IDs | 0 |
| NULL product IDs | 0 |
| NULL seller IDs | 0 |

### Week 3 — Data Quality & Workflow Orchestration

**Status: Completed**

Implemented:

**Apache Airflow Orchestration**
- Configured Apache Airflow in a separate Python virtual environment.
- Created an orchestration DAG using `BashOperator`.
- Integrated Python ingestion, data validation, and dbt transformation tasks.
- Configured task dependencies to enforce execution order.
- Successfully executed the end-to-end pipeline.

**Data Quality Validation**
- NULL `order_id` validation.
- Duplicate `order_id` validation.
- Valid `order_status` validation.
- Validation failure handling using non-zero exit codes.

**Monitoring & Reliability**
- Monitored task execution status and duration through the Airflow UI.
- Inspected task execution logs.
- Configured automatic retries and retry delays.
- Tested retry behavior using a simulated temporary failure.
- Verified that downstream tasks are blocked when upstream validation fails.

**Pipeline Execution Baseline**

| Task | Execution Time |
|---|---:|
| Data Ingestion | 9.83 seconds |
| Data Validation | 25.50 seconds |
| dbt Transformation | 6.20 seconds |

*Execution times represent one successful local pipeline run and may vary.*

## Project Structure

```text
ecommerce-data-pipeline/
│
├── data/
│   ├── raw/
│   └── warehouse/
│
├── dags/
│   ├── olist_ecommerce_pipeline.py
│   ├── olist_data_quality_test.py
│   └── olist_retry_test.py
│
├── src/
│   ├── ingestion.py
│   ├── validate_ingestion.py
│   └── inject_test_failure.py
│
├── ecommerce_dbt/
│   ├── models/
│   │   ├── staging/
│   │   ├── intermediate/
│   │   └── marts/
│   └── dbt_project.yml
│
├── .gitignore
└── README.md
```

## Upcoming Milestones

- [x] Week 1 — Data ingestion
- [x] Week 2 — dbt transformations and dimensional modeling
- [x] Week 3 — Data quality, orchestration, monitoring, and reliability
- [ ] Week 4 — Incremental loading, idempotency, optimization, and final documentation

## Dataset

Brazilian E-Commerce Public Dataset by Olist.

Source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## Project Goals

The long-term goal is to develop a reliable and maintainable data pipeline while exploring modern data engineering practices and building practical experience with analytical data infrastructure.