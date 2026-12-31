# AI-Powered Customer Feedback Management Platform

## Project Overview

A backend-focused customer feedback management platform built with FastAPI and PostgreSQL to help companies collect, manage, and analyze customer feedback using AI.

The platform integrates Google's Gemini API to analyze customer sentiment, categorize feedback, determine priority, summarize issues, and generate suggested responses.

Employees can review AI-generated responses, edit them when necessary, and approve them before sending them to customers.

The application follows a single-company architecture with three employee roles: Admin, Manager, and Support.

## Technology Stack

- **Language:** Python
- **Backend:** FastAPI
- **Database:** PostgreSQL 19
- **ORM:** SQLAlchemy
- **Migrations:** Alembic
- **Validation:** Pydantic
- **AI Integration:** Google Gemini API
- **Authentication:** JWT
- **Password Hashing:** Argon2
- **Email Delivery:** Gmail SMTP
- **Testing:** Pytest
- **Containerization:** Docker
- **CI/CD:** GitHub Actions
- **Version Control:** Git and GitHub

## Project Progress

### Phase 1: Requirements Gathering — Completed

- Defined project objectives and functional requirements.
- Finalized feedback management and AI analysis features.
- Established employee roles and feedback workflows.

### Phase 2: SRS Documentation — Completed

- Prepared the Software Requirements Specification.
- Documented functional requirements and planned system features.

### Phase 3: Technology Selection — Completed

- Selected the technologies required for backend development, database management, AI integration, security, and testing.

### Phase 4: System Architecture — Completed

- Designed the single-company application architecture.
- Defined database entities and relationships.
- Planned authentication, authorization, feedback, AI analysis, and analytics modules.

### Phase 5: Database Design — Completed

- Installed and configured PostgreSQL 19.
- Created the `customer_feedback_db` database.
- Integrated PostgreSQL with FastAPI using SQLAlchemy.
- Configured database sessions and environment variables.
- Initialized Alembic for database schema migrations.

**Application database tables:**

| Table | Purpose |
|---|---|
| `companies` | Stores company information and activation status. |
| `employees` | Stores employee details, password hashes, roles, and company association. |
| `products` | Stores product information and company association. |
| `feedbacks` | Stores customer feedback, product association, status, assignment, and timestamps. |
| `ai_analyses` | Stores AI results, employee review and approval details, priority overrides, and response-sending timestamps. |

**Database design and optimization:**

- Established primary keys, foreign keys, and unique constraints.
- Added CHECK constraints for employee roles, feedback status, sentiment, category, and priority.
- Added a composite unique constraint for product name and company.
- Configured SQLAlchemy ORM relationships, including the one-to-one Feedback–AIAnalysis relationship.
- Added indexes for feedback assignment, product filtering, status, and creation date.
- Removed redundant indexes.
- Created and applied database migrations using Alembic.
- Verified the database schema and migration status.

### Phase 6: Backend Development — Implemented

**6.1 Authentication and Security**

- Implemented password hashing and verification using Argon2.
- Implemented JWT access token generation with a 30-minute expiration.
- Added JWT decoding and signature verification.
- Handled invalid and expired tokens.
- Implemented employee authentication using `OAuth2PasswordBearer`.
- Added employee existence and active-account validation.
- Implemented reusable role-based access control using `require_role()` and `role_checker()`.

**6.2 Employee Management**

- Implemented employee creation, retrieval, update, and deactivation APIs.
- Restricted employee management operations to Admin employees.
- Added duplicate email validation.
- Implemented role validation for Admin, Manager, and Support.
- Implemented secure password hashing during employee creation.
- Used account deactivation instead of permanently deleting employee records.

**6.3 Product Management**

- Implemented product creation, retrieval, update, and deactivation APIs.
- Added duplicate product-name validation.
- Restricted product retrieval to products belonging to the Admin's company.
- Added a database-level composite unique constraint on product name and company.

**6.4 Feedback Management**

- Implemented customer feedback creation and retrieval APIs.
- Implemented feedback assignment to employees.
- Implemented feedback status management: Pending, In Progress, and Resolved.
- Added filtering by status, AI priority, and AI category.
- Implemented sorting by creation date.
- Added pagination using `limit` and `offset`.
- Restricted feedback retrieval to the authenticated employee's company.
- Integrated automatic AI analysis into feedback creation.

### Phase 7: AI Integration — Implemented

**7.1 Gemini API Integration**

- Integrated Google Gemini using the `google-genai` Python SDK.
- Configured API credentials through environment variables.
- Created `app/services/ai_service.py` to handle AI-based feedback analysis.
- Implemented structured JSON responses with predefined allowed values.

**7.2 AI-Powered Feedback Analysis**

Gemini analyzes customer feedback and generates:

- **Sentiment:** Positive, Negative, or Neutral.
- **Category:** Delivery, Product Quality, Payment, Customer Support, or App & Technical Issues.
- **Priority:** Critical, High, or Normal.
- **Issue Summary:** A short summary of the customer's problem.
- **Suggested Response:** A professional response for the customer.

**7.3 AI Analysis Storage**

- Integrated the AI service with the feedback creation endpoint.
- Automatically sends customer feedback to Gemini after feedback creation.
- Stores generated AI results in the `ai_analyses` table.
- Links each AI analysis to its feedback record using `feedback_id`.
- Returns feedback details with nested AI analysis information.

**7.4 Employee Review and Approval**

- Implemented APIs to retrieve, review, edit, and approve AI-generated responses.
- Stores employee-edited responses in `final_response`, preserving the original `suggested_response`.
- Supports approval of both edited responses and original AI suggestions.
- Records the approving employee in `approved_by` and approval time in `approved_at`.
- Restricts approval to Admin and Manager employees.
- Allows Admin and Manager employees to edit responses belonging to their company.
- Restricts Support employees to editing responses for feedback assigned to them.
- Prevents editing or approving an already-approved response.
- Keeps response editing and approval as separate operations.

**7.5 Employee Priority Override**

- Implemented an API to override AI-generated feedback priority.
- Supports Critical, High, and Normal priority values.
- Stores employee-adjusted priority in `final_priority`, preserving the original AI-generated `priority`.
- Records the employee responsible for the update in `priority_updated_by`.
- Allows Admin and Manager employees to override priorities for feedback belonging to their company.
- Restricts Support employees to feedback assigned to them.

**7.6 Approved Customer Response Delivery**

- Integrated Gmail SMTP for customer response delivery.
- Created `app/services/email_service.py` to handle email delivery.
- Configured SMTP credentials through environment variables.
- Implemented email sending using Python's `smtplib` and TLS encryption.
- Added an API to send approved responses to customers.
- Restricts response sending to Admin and Manager employees.
- Sends the employee-edited response when available; otherwise, sends the original AI-generated suggestion.
- Requires approval before sending.
- Records the sending timestamp in `response_sent_at`.
- Prevents repeated sending of an already-sent response.

**7.7 Feedback Analytics**

- Implemented a company-level analytics API.
- Restricted analytics access to Admin and Manager employees.
- Implemented total feedback count.
- Implemented feedback status distribution.
- Implemented AI sentiment and category distributions.
- Implemented effective priority distribution using `final_priority` when available, otherwise the original AI-generated `priority`.
- Ensured analytics queries are restricted to feedback belonging to the logged-in employee's company.

### Phase 8: Testing and Security — In Progress

**Completed Manual Testing**

- Verified password hashing and password verification.
- Verified JWT generation, decoding, and invalid-token handling.
- Tested employee login and JWT authentication through Swagger UI.
- Verified role-based authorization for Admin, Manager, and Support.
- Tested employee creation, retrieval, update, and deactivation.
- Verified duplicate employee email handling.
- Tested Product Management APIs, duplicate product-name handling, and non-existent product handling.
- Tested feedback assignment, status updates, filtering, sorting, and pagination.
- Tested Gemini feedback analysis using `test_ai.py`.
- Verified automatic AI analysis through feedback creation.
- Verified AI analysis records directly in PostgreSQL.
- Tested AI response editing and approval workflows.
- Verified that repeated approval and editing an approved response are rejected.

**Remaining Testing Activities**

- Unit testing using Pytest.
- API integration testing.
- Authentication and security testing.
- Priority override permissions and behavior.
- Approved customer response delivery using Gmail SMTP.
- Analytics results and role-based access restrictions.
- Support employee assignment restrictions.
- AI priority and category filtering.
- Validation and error-handling scenarios.
- Database operations and data consistency.
- End-to-end feedback-to-AI-analysis-to-approval-to-email workflow.
- Regression testing.

### Phase 9: Deployment — Planned

- Configure Docker for application containerization.
- Set up GitHub Actions CI to install dependencies and run Pytest on pushes and pull requests.
- Configure automated deployment after successful CI.
- Deploy the application.

### Phase 10: Portfolio Documentation — Planned

- Complete project documentation.
- Document application architecture and database design.
- Maintain API documentation.
- Prepare project demonstration and interview explanations.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application health check. |
| GET | `/db-test` | Tests PostgreSQL connectivity. |
| POST | `/auth/login` | Authenticates employees and generates JWT tokens. |
| POST | `/employees/` | Creates an employee. Admin only. |
| GET | `/employees/` | Retrieves all employees. Admin only. |
| GET | `/employees/{employee_id}` | Retrieves an employee by ID. Admin only. |
| PUT | `/employees/{employee_id}` | Updates employee details. Admin only. |
| PATCH | `/employees/{employee_id}/deactivate` | Deactivates an employee. Admin only. |
| POST | `/products/` | Creates a product. Admin only. |
| GET | `/products/` | Retrieves company products. Admin only. |
| GET | `/products/{product_id}` | Retrieves a product by ID. |
| PUT | `/products/{product_id}` | Updates product details. |
| PATCH | `/products/{product_id}/deactivate` | Deactivates a product. |
| POST | `/feedbacks/` | Creates feedback and triggers AI analysis. |
| GET | `/feedbacks/` | Retrieves company feedback with filtering, sorting, and pagination. |
| GET | `/feedbacks/{feedback_id}` | Retrieves an individual feedback record. |
| PATCH | `/feedbacks/{feedback_id}/assign` | Assigns feedback to an employee. |
| PATCH | `/feedbacks/{feedback_id}/status` | Updates feedback status. |
| GET | `/ai-analyses/{feedback_id}` | Retrieves AI analysis for feedback. |
| PATCH | `/ai-analyses/{feedback_id}/review` | Edits an AI-generated suggested response. |
| PATCH | `/ai-analyses/{feedback_id}/approve` | Approves an AI-generated response. |
| PATCH | `/ai-analyses/{feedback_id}/priority` | Overrides AI-generated priority. |
| POST | `/ai-analyses/{feedback_id}/send` | Sends an approved response to the customer. |
| GET | `/analytics/` | Retrieves company-level feedback analytics. |

## AI Analysis Workflow

1. A customer submits feedback through the feedback creation API.
2. The backend stores the feedback in PostgreSQL.
3. The feedback message is sent to Gemini.
4. Gemini generates sentiment, category, priority, issue summary, and a suggested response.
5. The backend stores the generated analysis in `ai_analyses`.
6. The API returns feedback details with nested AI analysis.
7. An employee retrieves and reviews the generated response.
8. The employee can edit the suggested response if necessary.
9. An authorized employee approves the response.
10. The application records approval details.
11. An authorized employee can override the AI-generated priority.
12. An authorized employee sends the approved response through Gmail SMTP.
13. The application records the response-sending timestamp.
14. Admin and Manager employees can retrieve company-level analytics.

## Response Review and Approval Logic

The `ai_analyses` table maintains separate fields for the original AI-generated response and the employee-edited response.

| Field | Purpose |
|---|---|
| `suggested_response` | Original Gemini-generated response. |
| `final_response` | Employee-edited response, when provided. |
| `approved_by` | Employee who approved the response. |
| `approved_at` | Approval timestamp. |
| `response_sent_at` | Timestamp when the response was sent. |

Two approval scenarios are supported:

1. **Edited response:** The employee edits the AI suggestion, saves it in `final_response`, and approves it.
2. **Original AI suggestion:** The employee approves the original suggestion without editing. In this case, `final_response` remains `NULL`.

Editing and approval are separate API operations. An edited response is not automatically approved. Already-approved responses cannot be edited or approved again, and a response must be approved before it can be sent.

## Priority Override Logic

The `ai_analyses` table stores:

- `priority` — Original AI-generated priority.
- `final_priority` — Employee-overridden priority, when provided.
- `priority_updated_by` — Employee who updated the priority.

For analytics and effective-priority filtering, the application uses `final_priority` when it is not `NULL`; otherwise, it uses the original AI-generated `priority`.

## Running the Backend

### 1. Clone the Repository

```bash
git clone https://github.com/Santosh10844/customer-feedback-platform.git
cd customer-feedback-platform
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root and configure the required PostgreSQL connection string, security settings, Gemini API key, and Gmail SMTP credentials.

Keep database credentials, API keys, and secret keys private. Never commit the `.env` file.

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

- **Database:** `customer_feedback_db`
- **PostgreSQL:** 19
- **Default port:** 5432
- **ORM:** SQLAlchemy
- **Migration tool:** Alembic

## Repository

GitHub: https://github.com/Santosh10844/customer-feedback-platform

## Current Project Status

The requirements, SRS documentation, technology selection, system architecture, and database design phases are complete.

Backend development and Gemini AI integration have been implemented. The application supports employee authentication and role-based access, employee and product management, customer feedback management, AI-powered feedback analysis, employee response review and approval, priority overrides, approved customer response delivery, and company-level analytics.

The next milestone is project testing, followed by deployment and final documentation.

**Current status: AI implementation completed; project testing, deployment, and final documentation remain.**