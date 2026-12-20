# AI-Powered Customer Feedback Management Platform

## Project Overview

A backend-focused customer feedback management platform designed to help companies collect, manage, and analyze customer feedback using AI.

The platform uses FastAPI and PostgreSQL, with an AI-powered workflow planned to analyze customer sentiment, categorize feedback, determine priority, summarize issues, and suggest responses.

The application follows a single-company architecture with three employee roles: Admin, Manager, and Support.

## Technology Stack

- Python
- FastAPI
- PostgreSQL 19
- SQLAlchemy 2.0
- Alembic
- Pydantic
- Pytest
- Docker
- External LLM API
- Git and GitHub

## Project Progress

### Phase 1: Requirements Gathering — Completed
- Defined the project objectives and requirements.
- Finalized the feedback management and AI analysis features.
- Established the employee roles and feedback workflow.

### Phase 2: SRS Documentation — Completed
- Prepared the Software Requirements Specification.
- Documented functional requirements and planned system features.

### Phase 3: Technology Selection — Completed
- Selected Python, FastAPI, PostgreSQL, SQLAlchemy, Alembic, Pydantic, and other supporting technologies.

### Phase 4: System Architecture — Completed
- Finalized the single-company application architecture.
- Defined the main database entities and their relationships.
- Planned the authentication, authorization, feedback, AI analysis, and analytics modules.

### Phase 5: Database Design — Completed

#### Database Setup
- Installed and configured PostgreSQL 19.
- Created the `customer_feedback_db` database.
- Integrated PostgreSQL with FastAPI using SQLAlchemy.
- Configured database sessions and environment variables.
- Initialized and configured Alembic for database migrations.

#### Application Database Tables

| Table | Purpose |
|---|---|
| `companies` | Stores company information and activation status. |
| `employees` | Stores employee details, hashed passwords, roles, and company association. |
| `products` | Stores product information and activation status. |
| `feedbacks` | Stores customer feedback, product association, status, assignment, and timestamps. |
| `ai_analyses` | Stores AI analysis results and employee review and approval information. |

#### Database Relationships
- Employees belong to a company.
- Products belong to a company.
- Feedback belongs to a company.
- Feedback can optionally be associated with a product.
- Feedback can optionally be assigned to an employee.
- Each feedback can have one AI analysis.
- AI analysis records employee approval and priority-update information.

#### Database Constraints
- Primary keys and foreign keys.
- Unique company email and employee email constraints.
- Unique feedback-to-AI-analysis relationship.
- Employee role CHECK constraint:
  - Admin
  - Manager
  - Support
- Feedback status CHECK constraint:
  - Pending
  - In Progress
  - Resolved
- AI sentiment CHECK constraint:
  - Positive
  - Negative
  - Neutral
- AI category CHECK constraint:
  - Delivery
  - Product Quality
  - Payment
  - Customer Support
  - App & Technical Issues
- AI priority CHECK constraint:
  - Critical
  - High
  - Normal
- AI final-priority CHECK constraint.

#### Database Index Optimization
- Added indexes to support feedback assignment and product filtering.
- Added a composite index for feedback status and creation date.
- Reviewed primary-key and unique-constraint indexes.
- Removed redundant indexes on primary-key columns.
- Verified the resulting database indexes in PostgreSQL.

#### Alembic Migration Management
- Created and applied database migrations using Alembic.
- Verified migration history and database schema.
- Confirmed that the database is synchronized with the latest migration.

**Latest migration revision:** `48d68ab1104d`

### Phase 6: Backend Development — Next
Planned implementation:

- Employee authentication using JWT.
- Secure password hashing.
- Role-based access control.
- Employee management APIs.
- Product management APIs.
- Feedback management and assignment APIs.
- Feedback filtering, sorting, and pagination.
- Company-level access restrictions.

### Phase 7: Testing
- Unit testing using Pytest.
- Integration testing.
- API and authorization testing.
- Database operation testing.

### Phase 8: Deployment
- Docker configuration.
- GitHub Actions for automated test execution.
- Application deployment.

### Phase 9: Portfolio Documentation
- Complete project documentation.
- API documentation.
- Architecture and database design documentation.
- Project demonstration and interview preparation.

## Currently Implemented API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Basic application health check. |
| GET | `/db-test` | Tests PostgreSQL connectivity. |
| POST | `/feedbacks` | Creates customer feedback. |
| GET | `/feedbacks` | Retrieves all stored feedback records. |
| GET | `/feedbacks/{feedback_id}` | Retrieves an individual feedback record; returns 404 if not found. |

## AI Analysis Workflow — Planned

The platform is designed to analyze customer feedback using an external LLM API.

Planned AI capabilities:

- Sentiment analysis.
- Feedback category detection.
- Priority classification.
- Main issue summarization.
- Suggested customer response generation.
- Employee review and approval of AI-generated responses.
- Employee priority overrides while preserving the original AI classification.

AI-generated responses will not be sent automatically. Employees will review and approve responses before they are sent to customers.

## Running the Backend

### 1. Clone the Repository

```bash
git clone https://github.com/Santosh10844/customer-feedback-platform.git
cd customer-feedback-platform
```

### 2. Create and Activate Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root and configure the PostgreSQL connection string.

Keep database credentials private and do not commit the `.env` file.

### 5. Apply Database Migrations

```bash
alembic upgrade head
```

### 6. Start the FastAPI Server

```bash
uvicorn app.main:app --reload
```

### 7. Open Swagger UI

http://127.0.0.1:8000/docs

## Database Configuration

- Database: `customer_feedback_db`
- PostgreSQL version: 19
- Default port: 5432
- ORM: SQLAlchemy 2.0
- Migration tool: Alembic

## Repository

GitHub: https://github.com/Santosh10844/customer-feedback-platform

## Current Project Status

Requirements gathering, SRS documentation, technology selection, system architecture, and database design have been completed.

The database contains five application tables with their relationships, constraints, and optimized indexes. The database schema is managed through Alembic migrations and is synchronized with the latest migration revision.

Basic feedback creation and retrieval APIs have been implemented and tested using Swagger UI.

**Next milestone:** Phase 6 — Backend Development, beginning with authentication and authorization.