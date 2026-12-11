# Brazilian E-Commerce Data Pipeline

An end-to-end data engineering and analytics portfolio project using the Brazilian E-Commerce Public Dataset by Olist.

## Project Overview

This project aims to build a local analytical data pipeline that transforms raw e-commerce datasets into structured analytical data marts.

The pipeline is designed to demonstrate practical skills in data ingestion, transformation, data quality, orchestration, and analytical modeling.

## Tech Stack

- Python
- DuckDB
- dbt Core
- Apache Airflow
- SQL
- Git & GitHub

## Architecture

```text
Olist CSV Dataset
       |
       v
Python Data Ingestion
       |
       v
DuckDB - Raw Layer
       |
       v
dbt Transformations
       |
       v
Analytical Data Marts
       |
       v
BI & Business Analytics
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

Total: approximately 1.56 million rows across 9 datasets.

### Week 2 — dbt Transformations & Dimensional Modeling

**Status: In Progress**

Implemented:
- Initialized dbt Core with DuckDB adapter.
- Configured dbt model layers and materializations.
- Defined source references for raw datasets.
- Built staging and intermediate transformation models.
- Developed analytical mart models.
- Implemented `fct_order_items` fact table.
- Applied SQL transformations, joins, and derived business metrics.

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
| Calculation errors | 0 |

**Data Quality Checks:**
- Row count consistency against the raw dataset.
- Composite key uniqueness (`order_id` + `order_item_id`).
- NULL checks on key identifier columns.
- Transaction value calculation validation.

### Upcoming Milestones

- [x] Week 1 — Data ingestion
- [x] Week 2 — dbt transformations and dimensional modeling
- [ ] Week 3 — Data orchestration and data quality
- [ ] Week 4 — Optimization, documentation, and final showcase

## Dataset

Brazilian E-Commerce Public Dataset by Olist.

Source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce