# AI-Powered Customer Feedback Management Platform

## Project Overview

A backend-focused customer feedback management platform designed to help companies collect, manage, and analyze customer feedback using AI.

The platform is being developed with **FastAPI and PostgreSQL**, with an AI-powered analysis workflow planned to identify customer sentiment, categorize feedback, determine priority, summarize issues, and suggest responses.

The system follows a single-company architecture, with employee roles for Admin, Manager, and Support.

## Technology Stack

- **Language:** Python
- **Backend Framework:** FastAPI
- **Database:** PostgreSQL 19
- **ORM:** SQLAlchemy 2.0
- **Database Migrations:** Alembic
- **Data Validation:** Pydantic
- **Authentication:** JWT (planned)
- **Testing:** Pytest
- **Containerization:** Docker
- **AI Integration:** External LLM API (planned)
- **Version Control:** Git and GitHub

## Current Implementation Status

### Completed

#### 1. Backend Setup
- Initialized the FastAPI application.
- Configured application metadata and the basic health-check endpoint.
- Integrated Swagger UI for API testing.
- Configured Git and GitHub repository.
- Created and configured the Python virtual environment.
- Managed project dependencies using `requirements.txt`.

#### 2. PostgreSQL Integration
- Installed and configured PostgreSQL 19.
- Created the `customer_feedback_db` database.
- Integrated PostgreSQL with FastAPI using SQLAlchemy.
- Configured SQLAlchemy database sessions.
- Implemented a database connectivity test endpoint.
- Configured environment variables for database credentials.

#### 3. Database Design and Migrations
- Initialized and configured Alembic.
- Created database tables using Alembic migrations.
- Established foreign key relationships between database tables.
- Added database CHECK constraints to enforce valid values.
- Reviewed and optimized database indexes.
- Removed redundant indexes where primary-key indexes already provide the required indexing.
- Verified database schema changes directly in PostgreSQL.

#### 4. Database Tables

The following application tables have been created:

| Table | Purpose |
|---|---|
| `companies` | Stores company information and account activation status. |
| `employees` | Stores employee details, hashed passwords, roles, and company association. |
| `products` | Stores company products, descriptions, and activation status. |
| `feedbacks` | Stores customer feedback, associated products, status, assignment, and submission timestamp. |
| `ai_analyses` | Stores AI-generated sentiment, category, priority, issue summary, and suggested response, along with employee review and approval details. |

Alembic also maintains the `alembic_version` table to track applied database migrations.

#### 5. Database Constraints and Indexes

- Primary keys and foreign key relationships.
- Unique constraint on company email.
- Unique constraint on employee email.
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
- Indexes for feedback assignment, product filtering, and status/date-based queries.
- Removed redundant indexes on primary-key columns.

#### 6. Feedback APIs

Implemented the following endpoints:

- `POST /feedbacks` — Creates customer feedback and stores it in PostgreSQL.
- `GET /feedbacks` — Retrieves all stored feedback records.
- `GET /feedbacks/{feedback_id}` — Retrieves an individual feedback record.
- HTTP 404 handling for feedback IDs that do not exist.

Created a Pydantic schema for feedback input validation.

Successfully tested feedback creation and retrieval using Swagger UI and verified stored records directly in PostgreSQL.

## Database Design

### Main Relationships

- `employees.company_id` references `companies.id`.
- `products.company_id` references `companies.id`.
- `feedbacks.company_id` references `companies.id`.
- `feedbacks.product_id` references `products.id` and is nullable to support general service feedback.
- `feedbacks.assigned_to` references `employees.id` and is nullable.
- `ai_analyses.feedback_id` references `feedbacks.id` and is unique.
- `ai_analyses.approved_by` references `employees.id`.
- `ai_analyses.priority_updated_by` references `employees.id`.

### AI Analysis and Employee Review

The database design supports:

- AI-generated sentiment, category, and priority.
- AI-generated issue summaries.
- AI-suggested customer responses.
- Employee-adjusted priority while preserving the original AI priority.
- Employee-edited and approved responses.
- Approval tracking through employee ID and timestamp.

The original AI-suggested response is preserved separately from the employee-approved final response.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Basic application health check. |
| GET | `/db-test` | Tests PostgreSQL connectivity. |
| POST | `/feedbacks` | Creates customer feedback. |
| GET | `/feedbacks` | Retrieves all stored feedback records. |
| GET | `/feedbacks/{feedback_id}` | Retrieves an individual feedback record; returns 404 if not found. |

## Planned Development

### 1. Authentication and Authorization
- JWT-based employee authentication.
- Secure password hashing.
- Role-based access control.
- Company-level access restrictions.

### 2. Employee Management
- Create and retrieve employee accounts.
- Update employee details and roles.
- Activate and deactivate employee accounts.

### 3. Product Management
- Create and retrieve products.
- Update product information.
- Activate and deactivate products.

### 4. Feedback Management
- Update feedback details.
- Assign feedback to employees.
- Update feedback status.
- Filter, sort, and paginate feedback records.
- Support both product-specific and general service feedback.

### 5. AI-Powered Feedback Analysis
- Sentiment analysis.
- Feedback category detection.
- Priority classification.
- Issue summarization.
- Suggested customer responses.
- Store AI analysis results in PostgreSQL.
- Employee review and approval workflow.

### 6. Analytics and Reporting
- Overall feedback statistics.
- Sentiment distribution.
- Category-wise feedback analysis.
- Priority distribution.
- Product-level feedback analytics.
- Identification of recurring customer issues.

### 7. Testing and Deployment
- Unit and integration testing using Pytest.
- Docker configuration.
- GitHub Actions for automated test execution.
- Deployment configuration.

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

Do not commit `.env` or expose database credentials.

### 5. Apply Database Migrations

```bash
alembic upgrade head
```

### 6. Start the FastAPI Server

```bash
uvicorn app.main:app --reload
```

### 7. Open Swagger UI

Visit:

http://127.0.0.1:8000/docs

## Project Status

**Current stage:** Database Design completed; backend development is in progress.

The FastAPI application, PostgreSQL integration, SQLAlchemy configuration, Alembic migrations, five application database tables, database constraints, index optimizations, and basic feedback APIs have been implemented.

The next development stages focus on authentication, role-based authorization, employee and product management, feedback workflows, AI integration, analytics, automated testing, and deployment.

## Repository

GitHub: https://github.com/Santosh10844/customer-feedback-platform