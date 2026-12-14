
# AI-Powered Customer Feedback Management Platform

## Project Overview

A backend-focused customer feedback management platform designed to help companies collect, manage, and analyze customer feedback using AI.

## Technology Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy 2.0
- Alembic
- Pydantic
- Pytest
- Docker
- External LLM API

## Current Implementation Status

### Completed

- Initial FastAPI application setup.
- Basic GET endpoint.
- Swagger UI API testing.
- Git and GitHub repository setup.
- PostgreSQL 19 installation and configuration.
- Created the `customer_feedback_db` database.
- Integrated PostgreSQL with FastAPI using SQLAlchemy.
- Configured SQLAlchemy database sessions.
- Added a database connectivity test endpoint.
- Initialized and configured Alembic.
- Created the `companies` table using Alembic migrations.
- Created the `employees` table using Alembic migrations.
- Established a foreign key relationship between employees and companies.
- Verified database tables in PostgreSQL.

### Planned

- Authentication and JWT-based authorization.
- Role-based access control.
- Company and employee management APIs.
- Customer feedback management.
- AI-powered feedback analysis.
- Feedback analytics.
- Automated testing using Pytest.
- Docker configuration.

## Database Configuration

- Database: `customer_feedback_db`
- PostgreSQL version: 19.0
- Default port: 5432

### Current Database Tables

- `companies` — Stores company information.
- `employees` — Stores employee information and company association.
- `alembic_version` — Tracks applied database migrations.

Database credentials are maintained locally and are not included in this repository.

## Running the Backend

Activate the virtual environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Open Swagger UI:

`http://127.0.0.1:8000/docs`

## Project Status

Initial backend setup, PostgreSQL integration, SQLAlchemy configuration, Alembic setup, and initial database tables are complete. Core backend features are under development.
