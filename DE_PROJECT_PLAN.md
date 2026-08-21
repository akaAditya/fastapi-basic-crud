# Enterprise Student Data Platform — Development Roadmap

## 1. Goal
This project is a data engineering portfolio system built on top of a FastAPI + MongoDB source application. The long-term objective is to progress from a basic student CRUD app to an end-to-end data platform with streaming, batch ingestion, warehouse processing, transformation, and dashboard analytics.

The project is divided into these layers:

- Source system: FastAPI + MongoDB
- Real-time pipeline: Kafka producer events
- Batch pipeline: Airflow + PySpark
- Warehouse: Snowflake (Azure-backed)
- Transformation: dbt
- Serving layer: FastAPI analytics endpoints + React dashboard

---

## 2. Weekly Roadmap

### Week 1 — Stabilize the source app
Goals:
- Confirm FastAPI app runs correctly
- Fix CORS, MongoDB config, and environment variables
- Validate JWT authentication flow
- Review CRUD endpoints for students
- Ensure API responses are predictable and clean

Deliverables:
- Working FastAPI app with MongoDB connectivity
- Auth routes working for register/login
- Student CRUD endpoints working
- Environment config documented in .env

### Week 2 — Data model and quality improvements
Goals:
- Standardize student schema fields
- Add validation rules and data quality checks
- Improve error responses
- Add MongoDB indexing for common queries
- Add timestamp fields for created/updated records

Deliverables:
- Clean student data model
- Better validation and error handling
- More production-ready API layer

### Week 3 — Synthetic data generation and bulk load
Goals:
- Generate 50k+ synthetic student records
- Use Faker or equivalent data generation script
- Add bulk ingestion flow
- Test performance and API behavior under load

Deliverables:
- Bulk dataset generation utility
- Performance sanity checks
- Documented sample dataset generation process

### Week 4 — Real-time event streaming with Kafka
Goals:
- Implement Kafka producer in FastAPI
- Fire events when students are created
- Define event schema and topic naming
- Validate message publishing

Deliverables:
- Producer integration with Kafka
- Example event payload
- Topic and event contract documentation

### Week 5 — Batch ingestion and Airflow
Goals:
- Create Airflow DAG for daily batch job
- Read MongoDB data using PySpark
- Transform raw student data into a defined raw schema
- Load into Snowflake staging area

Deliverables:
- Airflow DAG file
- PySpark job for batch ingestion
- Snowflake staging load process

### Week 6 — Data warehouse and dbt transformation
Goals:
- Define Bronze / Silver / Gold layers in Snowflake
- Create dbt models for clean and aggregated data
- Add features like CTEs, window functions, rolling metrics
- Build course and city-level metrics

Deliverables:
- dbt project structure
- Bronze/Silver/Gold models
- Aggregated reporting tables

### Week 7 — Analytics API and React dashboard
Goals:
- Create FastAPI analytics endpoints from Snowflake
- Expose summary metrics and trend data
- Build React dashboard components
- Show enrollment trends, top courses, top performers

Deliverables:
- FastAPI analytics routes
- React dashboard UI
- Endpoint-to-chart integration

### Week 8 — Hardening and portfolio polish
Goals:
- Improve security and configuration management
- Add logging and monitoring
- Test endpoints and pipelines
- Final documentation and architecture summary

Deliverables:
- Final project docs
- Readme and architecture notes
- Portfolio-ready demo setup

---

## 3. Folder-by-Folder Project Architecture

### Current project structure

```text
fastapi-basic-crud/
├── .env
├── .env.example
├── .gitignore
├── Dockerfile
├── requirements.txt
├── main.py
├── learning.py
├── convert_files.py
├── generate-data.py
├── config/
│   ├── db.py
│   └── security.py
├── models/
│   ├── student_schemas.py
│   └── user_schemas.py
├── routes/
│   ├── auth_routes.py
│   └── students_routes.py
├── static/
│   └── styles.css
├── templates/
│   ├── index.html
│   └── students.html
└── .venv/
```

### Target architecture for the full DE platform

```text
fastapi-basic-crud/
├── app/
│   ├── main.py
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   └── logging.py
│   ├── api/
│   │   ├── deps.py
│   │   ├── v1/
│   │   │   ├── routes/
│   │   │   │   ├── auth.py
│   │   │   │   ├── students.py
│   │   │   │   └── analytics.py
│   │   │   └── schemas/
│   │   │       ├── user.py
│   │   │       └── student.py
│   ├── services/
│   │   ├── student_service.py
│   │   ├── auth_service.py
│   │   └── kafka_service.py
│   ├── db/
│   │   ├── mongo.py
│   │   └── connection.py
│   ├── workers/
│   │   └── data_generator.py
│   └── utils/
│       ├── response.py
│       └── validators.py
├── streaming/
│   ├── kafka_producer.py
│   ├── kafka_consumer.py
│   └── event_schemas.py
├── batch/
│   ├── airflow/
│   │   └── dags/
│   │       └── student_ingestion_dag.py
│   └── pyspark/
│       └── student_batch_job.py
├── warehouse/
│   ├── snowflake/
│   │   └── schemas/
│   └── dbt/
│       ├── models/
│       ├── macros/
│       └── profiles.yml
├── data/
│   ├── raw/
│   ├── processed/
│   └── synthetic/
├── tests/
│   ├── test_auth.py
│   ├── test_students.py
│   └── test_analytics.py
├── frontend/
│   └── react-dashboard/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
├── .env.example
└── DE_PROJECT_PLAN.md
```

### Meaning of each area

- app/: main FastAPI application code and business logic
- config/: environment and DB setup
- routes/: API endpoints by feature area
- models/: Pydantic request/response definitions
- streaming/: Kafka producer and event contract logic
- batch/: Airflow and PySpark processing jobs
- warehouse/: Snowflake + dbt transformation logic
- frontend/: React dashboard for analytics
- tests/: API and pipeline validation

---

## 4. Sprint-by-Sprint Task List

### Sprint 1 — Foundation and app stability
Tasks:
- Fix environment configuration and .env setup
- Validate MongoDB connection
- Confirm app boots with Uvicorn
- Review and fix CORS config
- Complete JWT auth flow
- Add student register/login endpoints
- Validate CRUD operations on MongoDB
- Add proper status codes and error handling
- Document API endpoints

Definition of done:
- API app runs without crashes
- Auth works
- Students can be created/read/updated/deleted
- Data persists in MongoDB

### Sprint 2 — Data quality and bulk generation
Tasks:
- Define a full student schema
- Add required fields and validation
- Add timestamps and IDs
- Create synthetic data generator
- Produce 50k dataset for testing
- Run performance checks
- Optimize indexing and query patterns

Definition of done:
- Big dataset can be generated reliably
- Data quality is consistent
- Bulk dataset is usable in downstream pipeline testing

### Sprint 3 — Kafka real-time streaming
Tasks:
- Set up Kafka or local Kafka cluster
- Create producer client in FastAPI
- Publish event when student is created
- Add topic configuration and payload schema
- Validate event flow and message delivery

Definition of done:
- New student registration triggers Kafka event
- Event payload contains student metadata and timestamp
- Event is visible in Kafka topic

### Sprint 4 — Batch ingestion pipeline
Tasks:
- Create Airflow DAG
- Add PySpark job to read MongoDB data
- Enforce schema on incoming dataset
- Define raw warehouse table structure
- Load to Snowflake raw tables
- Add idempotency logic for repeated runs

Definition of done:
- DAG runs successfully
- Data lands in warehouse raw layer
- Duplicate ingestion is prevented

### Sprint 5 — Transformation and analytics engineering
Tasks:
- Setup Snowflake warehouse and schema
- Create dbt project
- Build Bronze/Silver/Gold models
- Add CTEs and window functions
- Aggregate metrics by course, month, city
- Generate top performer and trend reports

Definition of done:
- Clean transformed tables exist
- Reporting ready for dashboard consumption
- Aggregated queries return valid outputs

### Sprint 6 — Serving layer and dashboard
Tasks:
- Create analytics FastAPI endpoints
- Query warehouse Gold tables
- Return JSON summaries to frontend
- Build React dashboard UI
- Display charts and scorecards

Definition of done:
- Dashboard displays live analytics
- API endpoints return dashboard-ready data
- UI is polished for portfolio presentation

### Sprint 7 — Final hardening
Tasks:
- Add logging and health checks
- Protect secrets with environment variables
- Add tests for auth, CRUD, and analytics endpoints
- Document architecture and setup steps
- Fix edge cases and production pitfalls

Definition of done:
- Project is stable, documented, and presentable
- All core workflows are working end-to-end

---

## 5. Recommended project priorities

### Priority 1: Stable source system
Before any DE features, make sure the application is reliable.

### Priority 2: Data pipeline correctness
Batch and streaming must be deterministic and repeatable.

### Priority 3: Analytics quality
The value of the project is in the insight layer.

### Priority 4: User-facing dashboard
The final stage should present the architecture clearly in a polished UI.

---

## 6. Success criteria for the full project

By the end of the project, the following should be true:

- FastAPI source app runs reliably with MongoDB
- Auth and student CRUD are fully operational
- Real-time events are generated from student activity
- Batch jobs load data into Snowflake
- dbt transforms raw data into clean analytics tables
- FastAPI exposes analytics endpoints
- React dashboard shows course trends, records, and insights
- The whole project reads like a professional DE portfolio project

---

## 7. Final guidance
The best way to stay on track is to complete the project in layers rather than trying to build the full architecture at once.

A good rule is:

- complete source
- complete streaming
- complete batch
- complete warehouse
- complete analytics
- complete dashboard

This is the safest and most realistic roadmap for this FastAPI + MongoDB data engineering portfolio project.
