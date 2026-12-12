\# AI-Powered Customer Feedback Management Platform



\## Project Overview



A backend-focused customer feedback management platform designed to help companies collect, manage, and analyze customer feedback using AI.



\## Technology Stack



\- Python

\- FastAPI

\- PostgreSQL

\- SQLAlchemy 2.0

\- Alembic

\- Pydantic

\- Pytest

\- Docker

\- External LLM API



\## Current Implementation Status



\### Completed

\- Initial FastAPI application setup.

\- Basic GET endpoint.

\- Swagger UI API testing.

\- Git and GitHub repository setup.

\- PostgreSQL 19 installation and configuration.

\- Created the `customer\_feedback\_db` database.



\### Planned

\- PostgreSQL integration with FastAPI.

\- Database models and migrations.

\- Company and employee management.

\- Authentication and role-based authorization.

\- Customer feedback management.

\- AI-powered feedback analysis.

\- Feedback analytics.



\## Database Configuration



\- Database: `customer\_feedback\_db`

\- PostgreSQL version: 19.0

\- Default port: 5432



Database credentials are maintained locally and are not included in this repository.



\## Running the Backend



Activate the virtual environment:



```bash

venv\\Scripts\\activate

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



\## Project Status



Initial backend setup and PostgreSQL installation are complete. Database integration and core backend features are under development.

