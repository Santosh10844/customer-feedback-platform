

# AI-Powered Customer Feedback Management Platform

## Project Overview

A backend-focused customer feedback management platform designed to help companies collect, manage, and analyze customer feedback using AI.

The platform uses FastAPI and PostgreSQL, with an AI-powered workflow designed to analyze customer sentiment, categorize feedback, determine priority, summarize issues, and suggest responses.

Employees can review AI-generated responses, edit them when necessary, and approve responses before they are sent to customers.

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
- Google Gemini API
- Git and GitHub

## Project Progress

### Phase 1: Requirements Gathering — Completed

- Defined the project objectives and requirements.
- Finalized the feedback management and AI analysis features.
- Established employee roles and the feedback workflow.

### Phase 2: SRS Documentation — Completed

- Prepared the Software Requirements Specification.
- Documented functional requirements and planned system features.

### Phase 3: Technology Selection — Completed

- Selected Python, FastAPI, PostgreSQL, SQLAlchemy, Alembic, Pydantic, and other supporting technologies.

### Phase 4: System Architecture — Completed

- Finalized the single-company application architecture.
- Defined the main database entities and their relationships.
- Planned authentication, authorization, feedback, AI analysis, and analytics modules.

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
- SQLAlchemy ORM relationships connect Feedback and AIAnalysis models.
- AI analysis records employee approval and priority-update information.

#### Database Constraints

- Primary keys and foreign keys.
- Unique company email and employee email constraints.
- Unique feedback-to-AI-analysis relationship.
- Unique product name within a company using the composite unique constraint `uq_product_name_company` on `product_name` and `company_id`.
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

**Latest migration revision:** `96f42d93d869`

### Phase 6: Backend Development — In Progress

#### 6.1 Authentication and Security Utilities — Implemented

- Implemented secure password hashing using Argon2.
- Implemented password verification against stored password hashes.
- Implemented JWT access token generation.
- Configured JWT token expiration to 30 minutes.
- Implemented JWT decoding and signature verification.
- Added exception handling for invalid and expired tokens.
- Created `test_security.py` to manually verify password hashing, password verification, JWT generation, JWT decoding, and invalid-token handling.

#### 6.2 Authentication Dependencies — Implemented

- Created `dependencies.py` for employee authentication.
- Implemented JWT extraction using `OAuth2PasswordBearer`.
- Integrated JWT validation using existing security utilities.
- Extracted employee ID from the JWT `sub` claim.
- Implemented employee retrieval from PostgreSQL using SQLAlchemy.
- Added employee existence and active-account verification.
- Implemented `get_current_employee()` to provide the authenticated employee object to protected FastAPI endpoints.

#### 6.3 Login and Authorization — Partially Implemented

- Implemented the employee Login API using existing security utilities.
- Integrated `OAuth2PasswordRequestForm` for login credentials.
- Implemented employee lookup using email.
- Verified employee passwords against stored Argon2 hashes.
- Added inactive employee account validation.
- Generated JWT access tokens after successful authentication.
- Integrated Swagger UI OAuth2 authorization.
- Protected the `GET /feedbacks` endpoint using JWT authentication.
- Implemented reusable role-based access control using `require_role()` and `role_checker()`.
- Restricted `GET /feedbacks` access to Admin and Manager employees.
- Applied role-based access control to employee management APIs, restricting access to Admin employees.
- Successfully tested role-based access through Swagger UI:
  - Admin — 200 OK.
  - Manager — 200 OK.
  - Support — 403 Forbidden.
- Verified that authenticated employees without the required role cannot access protected endpoints.

#### 6.4 Employee Management — Implemented

- Implemented employee creation API (Admin only).
- Implemented retrieval of all employees (Admin only).
- Implemented retrieval of individual employees by ID (Admin only).
- Implemented employee details update API using PUT (Admin only).
- Implemented employee account deactivation API using PATCH (Admin only).
- Added duplicate email validation during employee creation and updates.
- Implemented employee role validation for Admin, Manager, and Support.
- Integrated secure password hashing during employee creation.
- Implemented employee deactivation by setting `is_active` to `false` instead of deleting the employee record.
- Inactive employee accounts are prevented from authenticating through the authentication dependency.
- Successfully tested employee creation, retrieval, update, and deactivation APIs.
- Verified employee deactivation directly in PostgreSQL.
- Verified duplicate email handling and role-based access restrictions.

#### 6.5 Product Management — Implemented

- Implemented product creation API (Admin only).
- Implemented retrieval of all products belonging to the Admin's company.
- Implemented retrieval of individual products by ID.
- Implemented product update API using PUT.
- Implemented product deactivation API using PATCH.
- Added duplicate product-name validation during product creation and updates.
- Implemented product deactivation by setting `is_active` to `false` instead of deleting the product record.
- Added a database-level composite unique constraint on `product_name` and `company_id` to prevent duplicate product names within the same company.
- Successfully tested all five Product Management APIs through Swagger UI.
- Verified duplicate product-name handling (409 Conflict).
- Verified non-existent product handling (404 Not Found).
- Verified product creation, retrieval, and updates.
- Verified updated product records directly in PostgreSQL.
- Verified product deactivation and active-status changes.

#### 6.6 Feedback Management — Implemented

- Implemented customer feedback creation.
- Implemented retrieval of all feedback records.
- Implemented retrieval of individual feedback records.
- Implemented feedback assignment to employees.
- Implemented feedback status management:
  - Pending
  - In Progress
  - Resolved
- Implemented feedback filtering by:
  - Status
  - AI priority
  - AI category
- Implemented sorting by feedback creation date:
  - Newest first
  - Oldest first
- Implemented pagination using `limit` and `offset`.
- Restricted feedback retrieval to the authenticated employee's company.
- Integrated automatic AI analysis into the feedback creation workflow.
- Successfully tested feedback assignment through Swagger UI.
- Successfully tested feedback status updates through Swagger UI.
- Verified status filtering through Swagger UI.
- Successfully tested sorting and pagination through Swagger UI.
- AI priority and category filtering are implemented; further comprehensive testing is pending.

### Phase 7: AI Integration — In Progress

#### 7.1 Gemini API Integration — Implemented

- Integrated Google Gemini API using the `google-genai` Python SDK.
- Configured Gemini API credentials using environment variables.
- Added the `google-genai` dependency to `requirements.txt`.
- Created `app/services/ai_service.py` to handle AI-based feedback analysis.
- Implemented the `analyze_feedback()` service function to send customer feedback to Gemini.
- Configured structured JSON responses with predefined allowed values.

#### 7.2 AI-Powered Feedback Analysis — Implemented

Gemini analyzes customer feedback and generates five fields:

- **Sentiment:** Positive, Negative, or Neutral.
- **Category:** Delivery, Product Quality, Payment, Customer Support, or App & Technical Issues.
- **Priority:** Critical, High, or Normal.
- **Issue Summary:** A short summary of the customer's problem.
- **Suggested Response:** A polite and professional response for the customer.

#### 7.3 AI Analysis Storage — Implemented

- Integrated the AI analysis service with the feedback creation endpoint.
- Automatically sends the customer's feedback message to Gemini after feedback creation.
- Stores generated AI analysis results in the `ai_analyses` table.
- Links AI analysis records to feedback using `feedback_id`.
- Implemented SQLAlchemy ORM relationships between Feedback and AIAnalysis models.
- Configured the one-to-one relationship between feedback and its AI analysis.
- Updated the feedback response schema to include nested AI analysis information.
- Verified that the feedback creation API returns feedback details along with the generated AI analysis.
- Successfully verified feedback and AI analysis records directly in PostgreSQL.

#### 7.4 Employee Review and Approval — Implemented

- Implemented an API to retrieve AI analysis for an individual feedback record.
- Implemented an API to allow employees to review and edit AI-generated suggested responses.
- Stores employee-edited responses separately in `final_response`, preserving the original `suggested_response`.
- Allows employees to approve the original AI-generated suggestion without editing it.
- Implemented a separate approval API to record employee approval.
- Records the approving employee in `approved_by`.
- Records the approval timestamp in `approved_at`.
- Restricted response approval to Admin and Manager employees.
- Allowed Admin and Manager employees to edit responses belonging to their company.
- Restricted Support employees to editing responses for feedback assigned to them.
- Prevented editing of already-approved responses.
- Prevented repeated approval of an already-approved response.
- Kept response editing and approval as separate operations.
- Successfully tested the following scenarios through Swagger UI:
  - Admin edited and approved an AI-generated response.
  - Manager approved an original AI-generated suggestion without editing it.
  - Manager edited an AI-generated response and subsequently approved the edited response.
  - Attempting to approve an already-approved response returned `400 Bad Request`.
  - Attempting to edit an already-approved response returned `400 Bad Request`.
  - Editing an unapproved response returned `200 OK`.
- Verified original AI suggestions, employee-edited responses, and approval information directly in PostgreSQL.

The original AI-generated suggestion is preserved in `suggested_response`. If an employee edits the suggestion, the edited version is stored in `final_response`. If the employee approves the original suggestion without editing it, `final_response` remains `NULL`.

Approval is recorded separately from sending a response to the customer. Customer response sending has not yet been implemented.

#### 7.5 Employee Priority Override — Planned

- Allow authorized employees to override AI-generated priority.
- Store employee-adjusted priority in `final_priority`.
- Preserve the original AI-generated priority.
- Record the employee responsible for the priority update in `priority_updated_by`.

### Phase 8: Analytics — Planned

- Implement feedback analytics.
- Track feedback by status, category, sentiment, and priority.
- Provide insights into customer feedback trends.

### Phase 9: Testing and Security — In Progress

#### Completed Manual Testing

- Manually verified password hashing and password verification.
- Manually verified JWT generation, decoding, and invalid-token handling.
- Successfully tested employee login through Swagger UI.
- Successfully tested JWT authentication on the protected `GET /feedbacks` endpoint.
- Successfully tested role-based authorization for Admin, Manager, and Support.
- Verified that Admin and Manager receive 200 OK and Support receives 403 Forbidden on `GET /feedbacks`.
- Successfully tested employee creation, retrieval, update, and deactivation APIs.
- Verified employee deactivation in PostgreSQL.
- Verified duplicate employee email handling.
- Successfully tested all five Product Management APIs.
- Verified duplicate product-name handling and non-existent product handling.
- Verified product creation, retrieval, updates, and deactivation.
- Verified product records and updates directly in PostgreSQL.
- Successfully tested feedback assignment and status management.
- Successfully tested feedback status filtering, sorting, and pagination.
- Successfully tested Gemini feedback analysis using `test_ai.py`.
- Successfully tested automatic AI analysis through the feedback creation API.
- Verified generated AI analysis records directly in PostgreSQL.
- Tested AI response editing and approval workflows.
- Verified that repeated approval and editing an approved response are rejected.
- Verified AI response changes and approval details directly in PostgreSQL.

#### Remaining Testing Activities

- Implement unit testing with Pytest.
- Implement integration testing.
- Expand API and authorization testing.
- Implement database operation testing.
- Validate authentication and access-control behavior.
- Test Support employee restrictions for feedback assignment.
- Test AI priority and category filtering using stored AI analysis records.
- Test error handling and invalid request scenarios.
- Perform comprehensive end-to-end testing.

### Phase 10: Deployment — Planned

- Configure Docker for application containerization.
- Set up GitHub Actions CI to install dependencies and run Pytest on pushes and pull requests.
- Configure automated deployment after successful CI.
- Deploy the application.

### Phase 11: Portfolio Documentation — Planned

- Complete project documentation.
- Maintain API documentation.
- Document architecture and database design.
- Prepare project demonstration and interview explanations.

## Currently Implemented API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Basic application health check. |
| GET | `/db-test` | Tests PostgreSQL connectivity. |
| POST | `/auth/login` | Authenticates employees and generates JWT access tokens. |
| POST | `/employees/` | Creates a new employee. Requires Admin role. |
| GET | `/employees/` | Retrieves all employees. Requires Admin role. |
| GET | `/employees/{employee_id}` | Retrieves an individual employee by ID. Requires Admin role. |
| PUT | `/employees/{employee_id}` | Updates employee name, email, and role. Requires Admin role. |
| PATCH | `/employees/{employee_id}/deactivate` | Deactivates an employee account by setting `is_active` to `false`. Requires Admin role. |
| POST | `/products/` | Creates a new product. Requires Admin role. |
| GET | `/products/` | Retrieves all products belonging to the Admin's company. Requires Admin role. |
| GET | `/products/{product_id}` | Retrieves an individual product by ID. Requires Admin role. |
| PUT | `/products/{product_id}` | Updates product name and description. Requires Admin role. |
| PATCH | `/products/{product_id}/deactivate` | Deactivates a product by setting `is_active` to `false`. Requires Admin role. |
| POST | `/feedbacks/` | Creates customer feedback, automatically triggers Gemini analysis, stores AI results, and returns nested AI analysis. |
| GET | `/feedbacks/` | Retrieves feedback belonging to the authenticated employee's company. Supports status, AI priority, and AI category filtering, sorting, and pagination. Requires JWT authentication and Admin or Manager role. |
| GET | `/feedbacks/{feedback_id}` | Retrieves an individual feedback record. |
| PATCH | `/feedbacks/{feedback_id}/assign` | Assigns feedback to an employee. |
| PATCH | `/feedbacks/{feedback_id}/status` | Updates feedback status. |
| GET | `/ai-analyses/{feedback_id}` | Retrieves AI analysis for a feedback record belonging to the authenticated employee's company. |
| PATCH | `/ai-analyses/{feedback_id}/review` | Allows employees to edit an AI-generated suggested response. Support employees can edit only feedback assigned to them. |
| PATCH | `/ai-analyses/{feedback_id}/approve` | Approves an AI-generated response. Requires Admin or Manager role. |

## AI Analysis Workflow

The platform uses the Google Gemini API to analyze customer feedback.

### Current Workflow

1. A customer submits feedback through the feedback creation API.
2. The backend saves the feedback in PostgreSQL.
3. The feedback message is sent to Gemini.
4. Gemini generates sentiment, category, priority, issue summary, and suggested response.
5. The backend stores the generated analysis in the `ai_analyses` table.
6. The API returns feedback details along with its nested AI analysis.
7. An employee retrieves and reviews the AI-generated response.
8. The employee can edit the suggested response if necessary.
9. An employee with approval permission approves the response.
10. The application stores approval details, including the approving employee and approval timestamp.

### Response Review and Approval Logic

The `ai_analyses` table maintains separate fields for the original AI-generated response and the employee-edited response.

- `suggested_response` stores the original Gemini-generated response.
- `final_response` stores an employee-edited response when changes are made.
- `approved_by` identifies the employee who approved the response.
- `approved_at` records the approval timestamp.

Two approval scenarios are supported:

1. **Edited response:** An employee edits the AI suggestion, saves the changes in `final_response`, and approves it.
2. **Original AI suggestion:** An employee decides that the original suggestion is suitable and approves it without editing. In this case, `final_response` remains `NULL`.

Editing and approval are separate API operations. An edited response is not automatically approved.

Already-approved responses cannot be edited or approved again.

Customer response sending is a separate pending implementation. The application must use the approved response when that feature is implemented.

### AI Analysis Database Fields

The `ai_analyses` table stores the original AI-generated analysis and employee decisions, including:

- `sentiment`
- `category`
- `priority`
- `issue_summary`
- `suggested_response`
- `final_response`
- `approved_by`
- `approved_at`
- `final_priority`
- `priority_updated_by`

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

Create a `.env` file in the project root and configure the PostgreSQL connection string, required security settings, and Gemini API key.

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

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Database Configuration

- Database: `customer_feedback_db`
- PostgreSQL version: 19
- Default port: 5432
- ORM: SQLAlchemy 2.0
- Migration tool: Alembic

## Repository

GitHub: [https://github.com/Santosh10844/customer-feedback-platform](https://github.com/Santosh10844/customer-feedback-platform)

## Current Project Status

Requirements gathering, SRS documentation, technology selection, system architecture, and database design have been completed.

The PostgreSQL database contains five application tables with their relationships, constraints, and indexes. Database schema management is handled through Alembic migrations and is synchronized with the latest migration revision, `96f42d93d869`.

Authentication and security utilities have been implemented using Argon2 and JWT. Password hashing, password verification, token generation, token decoding, and invalid-token handling have been manually verified.

JWT authentication dependencies have also been implemented to extract and validate tokens, retrieve employees from PostgreSQL, and verify employee account status.

The employee Login API has been implemented and tested successfully through Swagger UI. JWT access tokens are generated after successful authentication, and the `GET /feedbacks` endpoint is protected using JWT authentication.

Role-based access control has been implemented using reusable FastAPI dependencies. Access to `GET /feedbacks` is restricted to Admin and Manager employees. Testing through Swagger UI confirmed successful access for Admin and Manager (200 OK) and denied access for Support (403 Forbidden).

Employee Management APIs have been implemented and tested. Admin employees can create, retrieve, list, update, and deactivate employee accounts. Duplicate email validation, role-based access restrictions, and employee deactivation have been verified. Deactivated employee records are retained in PostgreSQL with `is_active` set to `false`.

Product Management APIs have also been implemented and tested successfully. Admin employees can create, retrieve, list, update, and deactivate products. Duplicate product-name validation, database-level composite unique constraints, and non-existent product handling have been implemented and verified. Product updates and deactivation are persisted in PostgreSQL.

Feedback Management APIs have been implemented, including feedback assignment, status management, filtering, sorting, and pagination. Feedback retrieval is restricted to the authenticated employee's company. Assignment, status updates, status filtering, sorting, and pagination have been tested through Swagger UI.

Gemini AI integration has been implemented using the `google-genai` SDK. Customer feedback is automatically analyzed during feedback creation. Gemini generates sentiment, category, priority, issue summary, and a suggested response. The generated results are stored in PostgreSQL in the `ai_analyses` table and returned as nested AI analysis in the feedback API response.

Employee review and approval of AI-generated responses have also been implemented. Employees can retrieve AI analysis, edit suggested responses, and approve responses through separate API endpoints. The original AI-generated suggestion is preserved, while employee-edited responses are stored separately. Admin and Manager employees can approve responses, and Support employees are restricted to editing feedback assigned to them.

Manual testing through Swagger UI confirmed successful editing and approval workflows, rejection of repeated approvals, and rejection of edits to already-approved responses. Database verification confirmed that original AI suggestions, employee-edited responses, and approval details are stored correctly.

Employee priority overrides, analytics, and customer response sending remain to be implemented.

**Next milestone:** Complete the remaining AI functionality, followed by comprehensive project testing, deployment, and final documentation.

