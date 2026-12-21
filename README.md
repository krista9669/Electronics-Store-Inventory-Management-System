# Electronics Store Inventory Management System (EIMS)

**Individual continuation by Krishitha Kankanala | Originally a Team 9 Software Engineering Project | PES University**

**Application Version:** `2.0.0`

EIMS is a web-based Electronics Store Inventory Management System designed to simplify and streamline inventory operations for electronics retail businesses. It was originally developed and submitted as a collaborative Team 9 project.

Following the group submission, I, Krishitha Kankanala, am continuing and maintaining the project independently in this repository. This continuation builds on the original team project; it does not claim sole authorship of the original submission. Post-submission updates are recorded in [POST_SUBMISSION_CHANGELOG.md](./POST_SUBMISSION_CHANGELOG.md).

The application provides centralized inventory management, supplier and branch management, purchase order processing, stock movement tracking, reporting, authentication, role-based access control, and audit logging.

Built using **Python, FastAPI, SQLAlchemy, SQLite/PostgreSQL, HTML, CSS, and JavaScript**, EIMS focuses on secure inventory operations, maintainable architecture, and reliable application functionality.

---

## Contents

1. [Project Origin and Current Maintainer](#1-project-origin-and-current-maintainer)
2. [Project Objectives](#2-project-objectives)
3. [Features and Functionalities](#3-features-and-functionalities)
4. [Technology Stack](#4-technology-stack)
5. [Project Documentation](#5-project-documentation)
6. [Testing and Quality Assurance](#6-testing-and-quality-assurance)
7. [Installation and Setup](#7-installation-and-setup)
8. [Database Configuration](#8-database-configuration)
9. [HTTPS and TLS Configuration](#9-https-and-tls-configuration)
10. [API Endpoints](#10-api-endpoints)
11. [Demo Accounts](#11-demo-accounts)
12. [Running Tests](#12-running-tests)
13. [Sprint History](#13-sprint-history)
14. [Git and Collaboration Workflow](#14-git-and-collaboration-workflow)
15. [Repository Structure](#15-repository-structure)
16. [Detailed User Guide and Workflows](#16-detailed-user-guide-and-workflows)
17. [Role and Permission Matrix](#17-role-and-permission-matrix)
18. [Configuration Reference](#18-configuration-reference)
19. [Data Model and Business Rules](#19-data-model-and-business-rules)
20. [Deployment, Operations, and Troubleshooting](#20-deployment-operations-and-troubleshooting)
21. [Future Scope](#21-future-scope)
22. [Project Information](#22-project-information)

---

## 1. Project Origin and Current Maintainer

The original EIMS submission was developed collaboratively by **Team 9** for the Software Engineering project at PES University.

The current post-submission continuation is maintained individually by **Krishitha Kankanala** ([GitHub](https://github.com/krista9669)). New features, fixes, and documentation updates in this repository belong to this continuation; the original group-project work remains attributed to Team 9.

---

## 2. Project Objectives

The primary objectives of EIMS are to:

- Digitize electronics store inventory operations.
- Maintain accurate component and stock information.
- Manage suppliers, branches, and purchase orders.
- Track stock additions and deductions.
- Provide inventory insights through dashboards and reports.
- Enforce secure authentication and role-based access control.
- Maintain audit trails for important system operations.
- Monitor system availability and downtime.
- Improve software quality through automated testing and continuous integration.

---

## 3. Features and Functionalities

### 3.1 Authentication and Role-Based Access Control

- User authentication for protected application functionality.
- Role-based permissions for Admin, Manager, and Staff users.
- Super Admin-only user listing and account creation for supported non-Super-Admin roles.
- Restricted inventory operations according to assigned permissions.
- JWT-based authentication returned by the login API and also issued as an HTTP-only session cookie for the browser.
- Same-origin requests include the session cookie automatically; the frontend does not persist the bearer token in browser storage.
- For smooth page navigation, the browser may cache the last verified role in tab session storage; this role hint is not a credential and does not replace server-side authentication or authorization.
- Session expiration is controlled by both token lifetime and the configured inactivity timeout.
- Lock accounts for 14 hours after three consecutive failed password attempts.
- Authorization checks for protected API endpoints.
- A successful login resets the failed-login counter.

### 3.2 Inventory Management

- Create, view, update, and delete inventory components.
- Search components by name, SKU, or category; search results show related supplier, branch, available quantity, and unit price.
- While a search is active, keep matching component rows visible and hide summary cards, charts, low-stock alerts, filters, and management actions to focus the page on search results.
- Filter inventory by category, supplier, branch, and stock status.
- Sort inventory using supported fields and sort orders.
- Generate unique SKUs for inventory components.
- Update unit prices, supplier details, branch assignments, and reorder levels.
- Validate inventory fields and numeric inputs.
- Show an inventory result count that follows the current search and filters.
- Open a component detail view to see its complete record, image, stock status, and movement history.
- Display summary cards for component count, stock value, and low-stock count.
- Display category and stock-over-time charts, plus a low-stock alert with a shortcut to the affected items.
- Classify stock into:
  - In Stock
  - Low Stock
  - Out of Stock

### 3.3 Supplier and Branch Management

- Add and manage suppliers.
- Maintain supplier information for inventory components.
- Manage store branches.
- Assign inventory components to branches.
- Reuse supplier and branch information across component forms and inventory filters.

### 3.4 Stock Movement Management

- Record stock-in and stock-out operations.
- Require a positive whole-number quantity and a non-empty reason for each movement.
- Automatically update inventory quantities.
- Maintain stock movement history for individual components.
- Display movement type, quantity, reason, date, time, and responsible user's role.
- Provide a responsive stock movement history interface.
- Prevent a stock-out request from reducing inventory below zero.
- Record purchase-order receipts as stock-in movements as well as purchase-order receipt records.

### 3.5 Purchase Order Management

- Create purchase orders for suppliers.
- Track order number, supplier, order date, status, line items, ordered quantities, received quantities, and remaining quantities.
- Support partial and complete order receiving.
- Record received quantities.
- Update inventory based on received stock.
- Maintain a receipt history for each order.
- Reject duplicate item lines in a new order and prevent a repeated receiving request from applying stock twice.
- Prevent invalid transitions, such as cancelling an order after stock has already been received.

### 3.6 Component Image Management

- Upload component images in PNG, JPEG, and WebP formats.
- Enforce a maximum upload size of 5 MB.
- Replace or remove existing component images.
- Store image files in `uploads/components/`.
- Persist image references with component records.

Uploaded images are runtime data and are excluded from Git. Persistent storage and appropriate backups are required for deployments.

### 3.7 Dashboard and Inventory Insights

- Navigate between Overview, Inventory, Purchase Orders, Reports, and Activity Logs using the main navigation.
- Open workspace pages directly at `/dashboard`, `/inventory`, `/purchase-orders`, `/reports`, and `/activity`.
- Present a booklet-style Overview that introduces the Inventory, Purchase Orders, and Reports workspaces.
- Show a live Recent Activity feed on Overview, summarizing the latest supported inventory, supplier, branch, image, and order changes.
- Display inventory summary cards, low-stock alerts, and charts on the Inventory page.
- Provide dashboard summary data through `GET /api/dashboard`, including component count, stock value (quantity multiplied by unit price), low-stock items, recently added items, category totals, and stock trends.
- Refresh the visible activity feed after recorded changes and every 10 seconds while the page is visible.
- Support persistent light and dark theme preferences.

### 3.8 Stock Availability Reporting

**API endpoint:** `GET /api/reports/availability`

The stock availability report provides information about the current inventory status of active components.

It includes:

- Component quantities.
- Stock classifications.
- Current inventory availability information.
- Exclusion of inactive components.

The report page can filter by In Stock, Low Stock, or Out of Stock. It can export the filtered result as PDF, Excel (`.xlsx`), or CSV. Viewing and exporting this report requires Admin or Super Admin access.

### 3.9 Monthly System Availability Reporting

**API endpoint:** `GET /api/reports/system-availability`

The monthly system availability feature provides a report for a selected month and year using recorded monitoring information.

The report considers:

- Recorded system availability checks.
- Monitoring coverage.
- Downtime incidents.
- Scheduled maintenance periods.
- Calculated availability percentage when sufficient data is available.
- Comparison against the configured availability target of 99.5%.

Incomplete or unavailable monitoring data is handled explicitly rather than presenting an unsupported availability result.

### 3.10 Validation, Security, and Auditability

- Required-field and numeric input validation.
- Structured API error responses.
- Authentication and authorization for protected operations.
- Role-based restrictions.
- HTTPS enforcement and TLS configuration support.
- Audit logging for supported operations.
- Change history with the acting user, UTC timestamp, action, and before/after details stored in the configured database and `change_history.csv`.
- Persistent user action logs.
- Security-focused automated tests.

### 3.11 Guided Website Tour and Contextual Help

- Start the complete website tour from the Overview page.
- Follow a step-by-step tour through the Overview, Inventory, Purchase Orders, and Reports pages.
- Use Previous, Next, Skip, or the close control; finishing or exiting returns the user to Overview.
- See a progress indicator and a spotlight around the feature being explained.
- Receive role-aware explanations: steps for management-only controls are omitted for Staff users, and Reports steps are only shown to roles that can open Reports.
- Open a floating **Need help?** control on supported workspace pages to see page-specific guidance without starting the complete tour.

### 3.12 Activity, Audit, and Change History

EIMS has several history views with different purposes:

| View | What it records or displays | Access |
|---|---|---|
| Recent Activity | A short, human-readable list of the latest supported changes on Overview | Any authenticated user |
| Activity Logs | Detailed component audit and change-log records | Manager, Admin, or Super Admin |
| User Action Logs | Sign-in and account-management events | Super Admin |
| Stock Movement History | Stock-in and stock-out events for one component | Any authenticated user can view; Manager/Admin/Super Admin can create movements |
| Purchase Order Receipts | Per-item delivery records, quantities, time, and receiving user | Any authenticated user can view |

Change records are written to the configured database and appended to the CSV file configured by `EIMS_CHANGE_LOG_CSV`. The CSV is an export/audit aid; the database remains the application's primary data store.

---

## 4. Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| ORM | SQLAlchemy |
| Databases | SQLite, PostgreSQL |
| PostgreSQL Driver | psycopg |
| Frontend | HTML, CSS, JavaScript |
| Testing Framework | Pytest |
| Linting | Ruff |
| Optional Coverage Tooling | pytest-cov (install separately if not present in the environment) |
| Historical Test Reporting | Pytest/coverage reports stored under `docs/reports/` |
| API Documentation | FastAPI Swagger UI |
| Containerization | Docker |
| Version Control | Git, GitHub |
| Continuous Integration | GitHub Actions |

### Application Architecture

The application is organized into logical components:

1. **Presentation Layer** – HTML, CSS, and JavaScript frontend.
2. **Application Layer** – FastAPI routes and request handling.
3. **Security Layer** – Authentication and authorization.
4. **Business Logic Layer** – Inventory, suppliers, branches, stock movements, purchase orders, and reporting.
5. **Data Access Layer** – SQLAlchemy models and repository operations.
6. **Persistence Layer** – SQLite or PostgreSQL database and component image storage.

### API Error Handling

API errors use a consistent JSON structure across supported endpoints.

Example:

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Request validation failed.",
    "details": []
  },
  "detail": []
}
```

The `error.code` identifies the failure category, while `error.message` is safe for display to clients. Validation details identify invalid request fields. Unexpected server errors return a generic message without exposing implementation details or stack traces.

For additional architectural details, refer to the [Architecture Documentation](docs/ARCHITECTURE.md).

---

## 5. Project Documentation

The project documentation is maintained in the `docs/` directory.

### 5.1 Software Engineering Documents

| Document | Description |
|---|---|
| [Software Requirements Specification (SRS)](docs/9_SRS_updated.pdf) | Functional and non-functional requirements, constraints, and acceptance criteria |
| [Software Architecture Document (SAD)](docs/9_SAD_updated.pdf) | Application architecture, components, workflows, and design decisions |
| [Software Test Plan](docs/9_TestPlan_updated.pdf) | Testing strategy, test cases, and requirements traceability |
| [UML Component Diagram](docs/UML_diagram.png) | Visual representation of the application's component architecture |
| [Architecture Documentation](docs/ARCHITECTURE.md) | Module responsibilities and application structure |
| [API Documentation](docs/API.md) | API endpoints, request handling, and response details |

### 5.2 Testing and Quality Assurance Reports

| Report | Description |
|---|---|
| [Unit Testing Report](docs/reports/9_Unit_Testing_Report.pdf) | Unit test cases and execution results |
| [Integration Testing Report](docs/reports/9_Integration_Test_Report.pdf) | Integration test execution results |
| [System Validation Report](docs/reports/9_System_Validation_Report.pdf) | Integration, security, scalability, and system validation results |
| [Code Coverage Report](docs/reports/9_Code_Coverage_Report.pdf) | Statement and line coverage measurements |
| [Branch Coverage Report](docs/reports/9_Branch_Coverage_Report.pdf) | Branch-aware coverage measurements |

---

## 6. Testing and Quality Assurance

EIMS uses automated unit, integration, security, and system-level tests to verify application functionality.

### 6.1 Test Execution Results

The recorded complete project test execution reported:

| Metric | Result |
|---|---:|
| Total tests executed | 181 |
| Passed | 181 |
| Failed | 0 |
| Overall test pass rate | 100% |
| Execution environment | Python 3.12.7 |
| Testing framework | Pytest 8.3.5 |

These figures are a historical validation snapshot, not a guarantee about the current working tree. Run the commands in [Running Tests](#12-running-tests) to verify the version you have checked out.

### 6.2 Unit Testing

Selected unit test modules cover:

- Dashboard summary functionality.
- Inventory validation.
- Stock classification.
- Unique SKU generation.
- Stock value calculations.
- Search input handling.
- Password hashing and verification.
- Password security validation.

**Recorded result:** 13 tests passed.

### 6.3 System Validation

System validation covers integrated application functionality, including:

- Authentication and authorization.
- Branch management.
- Component image management.
- Purchase order processing.
- Stock movement management.
- Supplier management.
- Reporting APIs.
- System availability reporting.
- Security and role permissions.
- Scalability and transport security checks.

**Recorded result:** 98 tests passed.

### 6.4 Code Coverage

Line coverage was measured using `pytest-cov`.

| Metric | Result |
|---|---:|
| Statements | 1,139 |
| Missed statements | 172 |
| Line coverage | **85%** |

### 6.5 Branch Coverage

Branch-aware coverage was measured using the coverage tool with branch measurement enabled.

| Metric | Result |
|---|---:|
| Branch opportunities | 250 |
| Partially covered branch points | 53 |
| Combined statement-and-branch coverage | **83%** |

The 83% value represents combined coverage reported by the tool, not a separately calculated branch-only percentage.

### 6.6 Continuous Integration

The project uses GitHub Actions on pushes and pull requests.

The workflow installs `requirements.txt`, runs `ruff check app tests`, and executes `pytest -q`. Check GitHub Actions for the current result instead of relying on an old status snapshot.

[View GitHub Actions](https://github.com/krista9669/Electronics-Store-Inventory-Management-System/actions)

---

## 7. Installation and Setup

### Prerequisites

- Python 3.12 or a compatible version supported by the project dependencies.
- Git.
- PowerShell on Windows or a compatible terminal on macOS/Linux.

### Step 1: Clone the Repository

```bash
git clone https://github.com/krista9669/Electronics-Store-Inventory-Management-System.git

cd Electronics-Store-Inventory-Management-System
```

### Step 2: Create a Virtual Environment

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux**

```bash
python -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

The pinned requirements include the application server, FastAPI, SQLAlchemy, JWT support, PostgreSQL's psycopg driver, image processing, report generation, and the Pytest/coverage tools. Installing the full requirements file is the simplest setup for development and tests.

### Step 4: Start the Application

```bash
python run_local.py
```

`run_local.py` starts Uvicorn with auto-reload, binds to `127.0.0.1`, and uses port `8000`. It disables HTTPS redirection for local HTTP development unless `EIMS_ENFORCE_HTTPS` has already been set in the process environment.

### Step 5: Access the Application

| Resource | Address |
|---|---|
| Local Application | http://127.0.0.1:8000 |
| Interactive API Documentation | http://127.0.0.1:8000/docs |

Useful service checks:

| Endpoint | Expected use |
|---|---|
| `GET /health` | Confirms that the API process is responding. |
| `GET /ready` | Confirms that the application can execute a database query. |
| `GET /docs` | Opens the interactive OpenAPI/Swagger documentation. |

The application initializes its database schema when the FastAPI application starts. On a new development database, demo users and sample inventory are seeded only when `EIMS_SEED_DEMO_DATA` is enabled. See [Demo Accounts](#11-demo-accounts) and the [configuration reference](#18-configuration-reference).

> **Local configuration note:** `run_local.py` does not load a `.env` file by itself. Set environment variables in the terminal before starting it. Docker Compose does load the `.env` file referenced by its `env_file` setting.

---

## 8. Database Configuration

EIMS supports SQLite and PostgreSQL through SQLAlchemy.

### 8.1 SQLite

SQLite is the default database configuration.

The application uses the following default database URL:

```text
sqlite:///./eims.db
```

No separate database server is required for local SQLite development. The relative path is resolved from the process working directory, so run the application from the repository root to keep `eims.db` there. The database contains users, inventory, suppliers, branches, purchase orders, stock movements, and history records; it should be backed up together with uploaded images when the data matters.

The database URL can be changed with `EIMS_DATABASE_URL`. Keep the URL consistent across restarts: switching database URLs makes the application appear to have lost its previous data because it is now reading a different database.

### 8.2 PostgreSQL Setup

PostgreSQL can be used by configuring the `EIMS_DATABASE_URL` environment variable.

#### Step 1: Start PostgreSQL

One option is to run PostgreSQL using Docker:

```powershell
docker run --name eims-postgres `
  -e POSTGRES_USER=eims `
  -e POSTGRES_PASSWORD=eims-viva-password `
  -e POSTGRES_DB=eims `
  -p 5432:5432 -d postgres:16
```

#### Step 2: Configure the Database Connection

```powershell
$env:EIMS_DATABASE_URL = "postgresql+psycopg://eims:eims-viva-password@localhost:5432/eims"
```

For local development, HTTPS enforcement can be disabled:

```powershell
$env:EIMS_ENFORCE_HTTPS = "false"
```

#### Step 3: Start the Application

```powershell
python -m uvicorn app.main:app --reload
```

Environment variables must be set in the same shell before starting the process. Restart the application after changing database, cookie, secret, HTTPS, or session settings; configuration is read when the application module is imported.

### 8.3 PostgreSQL Database Verification

Connect to the PostgreSQL database:

```powershell
docker exec -it eims-postgres psql -U eims -d eims
```

Useful PostgreSQL commands:

```sql
\dt

\d users

\d user_action_logs

SELECT id, username, role, active
FROM users
ORDER BY id;

SELECT timestamp, username, role, action, resource, details
FROM user_action_logs
ORDER BY timestamp DESC;

SELECT action, COUNT(*)
FROM user_action_logs
GROUP BY action
ORDER BY action;

\q
```

### 8.4 PostgreSQL Validation Screenshots

The following screenshots document PostgreSQL database validation and table inspection.

**Database Relations**

![PostgreSQL List of Relations](docs/screenshots/list-of-relations.png)

**Users Table**

![PostgreSQL Users Table](docs/screenshots/users-table.png)

**Audit Logs Table**

![PostgreSQL Audit Logs Table](docs/screenshots/audit-logs.png)

**Components Table**

![PostgreSQL Components Table](docs/screenshots/components-table.png)

The API equivalents are `GET /api/users` and `GET /api/user-action-logs`, both restricted to the Super Admin.

Component audit logs remain available to Manager, Admin, and Super Admin users through `GET /api/audit-logs`.

---

## 9. HTTPS and TLS Configuration

The application supports HTTP-to-HTTPS redirection and a dedicated TLS launcher. `run_local.py` is intended for local development; `run_https.py` starts Uvicorn with a TLS certificate and private key.

For local development, HTTPS enforcement can be disabled using:

```powershell
$env:EIMS_ENFORCE_HTTPS = "false"
```

For TLS deployment, configure a certificate and private key.

**Windows PowerShell:**

```powershell
$env:EIMS_TLS_CERTFILE = "C:\path\to\certificate.pem"
$env:EIMS_TLS_KEYFILE = "C:\path\to\private-key.pem"

python run_https.py
```

### Deployment Considerations

- Configure a valid TLS certificate and private key.
- Use TLS 1.2 or later.
- Keep production credentials and private keys outside version control.
- Use secure, deployment-specific credentials.
- Set a unique `EIMS_SECRET_KEY` with at least 32 characters when `EIMS_ENVIRONMENT=production`.
- Set `EIMS_COOKIE_SECURE=true` when the browser accesses the application over HTTPS.
- Do not use the development fallback secret or demo account passwords in production.
- Configure persistent storage for uploaded component images.
- Back up the database, uploaded images, and change-history records according to the deployment's recovery requirements.
- Configure HTTPS redirection appropriately when using a reverse proxy.

The Docker image's default command is plain HTTP on port `8000`; Docker Compose does not itself configure TLS. For a public deployment, terminate TLS at a correctly configured reverse proxy or use `run_https.py` with mounted certificate files. Do not expose a production instance over plain HTTP.

---

## 10. API Endpoints

The API uses JSON for ordinary request and response bodies. Image uploads use multipart form data; report exports return downloadable files. The browser authenticates with the HTTP-only `eims_session` cookie. API clients may also use the bearer-token mechanism. All role labels below refer to authenticated users; `Manager+` means Manager, Admin, or Super Admin.

| Method | Endpoint | Purpose and access |
|---|---|---|
| `POST` | `/api/auth/login` | Authenticate; public endpoint. Returns a token and sets the browser session cookie. |
| `POST` | `/api/auth/logout` | Clear the session cookie; authenticated. |
| `GET` | `/api/me` | Return the current authenticated user's ID, username, and role. |
| `GET` | `/api/categories` | List active inventory categories; authenticated. |
| `GET` | `/api/suppliers` | List supplier names for inventory filters; authenticated. |
| `GET` | `/api/suppliers/catalog` | List persisted supplier records and IDs; authenticated. |
| `POST` | `/api/suppliers` | Create a supplier; Manager+. |
| `GET` | `/api/branches` | List branches; authenticated. |
| `POST` | `/api/branches` | Create a branch; Manager+. |
| `GET` | `/api/inventory` | List/search/filter/sort active components; authenticated. |
| `POST` | `/api/inventory` | Create a component; Manager+. |
| `GET` | `/api/inventory/{component_id}` | Get component details; authenticated. |
| `PATCH` | `/api/inventory/{component_id}` | Update supported component fields; Manager+. |
| `DELETE` | `/api/inventory/{component_id}` | Deactivate a component; Manager+. |
| `POST` / `DELETE` | `/api/inventory/{component_id}/image` | Upload, replace, or remove a component image; Manager+. |
| `GET` | `/api/inventory/{component_id}/movements` | Read a component's stock movement history; authenticated. |
| `POST` | `/api/inventory/{component_id}/movements` | Record a stock movement; Manager+. |
| `GET` | `/api/dashboard` | Read inventory summary metrics and chart data; authenticated. |
| `GET` | `/api/dashboard/recent-activity` | Read the latest change summaries; authenticated. |
| `GET` | `/api/purchase-orders` | List purchase orders; authenticated. |
| `POST` | `/api/purchase-orders` | Create a purchase order; Manager+. |
| `GET` | `/api/purchase-orders/{purchase_order_id}` | Read an order and its lines; authenticated. |
| `PATCH` | `/api/purchase-orders/{purchase_order_id}/status` | Change an editable order status; Manager+. |
| `POST` | `/api/purchase-orders/{purchase_order_id}/receive` | Record a partial or complete delivery; Manager+. |
| `GET` | `/api/purchase-orders/{purchase_order_id}/receipts` | Read an order's receipt history; authenticated. |
| `GET` | `/api/reports/availability` | Read stock-availability results, optionally filtered by status; Admin/Super Admin. |
| `GET` | `/api/reports/availability/export` | Download PDF, Excel, or CSV availability report; Admin/Super Admin. |
| `GET` | `/api/reports/system-availability` | Read system availability for a selected month and year; Manager+. |
| `GET` | `/api/audit-logs` | Read component audit records; Manager+. |
| `GET` | `/api/change-logs` | Read detailed change records; Manager+. |
| `GET` | `/api/user-action-logs` | Read sign-in/account action records; Super Admin only. |
| `GET` / `POST` | `/api/users` | List or create supported user accounts; Super Admin only. |
| `GET` | `/health` | Process health check; public. |
| `GET` | `/ready` | Database readiness check; public. |

For accepted query parameters, exact request schemas, response models, and error formats, use [API Documentation](docs/API.md) or the live Swagger UI at `/docs`. The API returns standard HTTP status codes and a structured JSON error body for application errors; do not assume that every endpoint has the same response schema.

### Common Query Parameters

`GET /api/inventory` accepts the following parameters:

| Parameter | Default | Meaning |
|---|---|---|
| `search` | None | Case-insensitive partial match against component name, SKU, or category. Input is trimmed and limited to 120 characters. |
| `category` | None | Exact category filter. |
| `supplier` | None | Exact supplier filter. |
| `branch` | None | Exact branch filter. |
| `status` | None | One of `in-stock`, `low-stock`, or `out-of-stock`. |
| `sort` | `id` | Sort field: `id`, `name`, `quantity`, `unit_price`, or `price`. Prefix a field with `-` for descending order. Admin and Super Admin can also use `date_added` or `date`. |
| `limit` | `100` | Page size from 1 through 500. |
| `offset` | `0` | Number of matching records to skip; must be non-negative. |

Example:

```text
/api/inventory?search=ESP32&supplier=TechSource&branch=Main%20Branch&status=low-stock&sort=-quantity&limit=50&offset=0
```

The availability report accepts an optional `status` using the same three stock-status values. The system-availability report requires `year` from 2000 through 2100 and `month` from 1 through 12.

### Request Body Examples

These are minimal examples; the live OpenAPI documentation lists the complete schema and validation rules.

Login:

```json
{
  "username": "<username>",
  "password": "<password>"
}
```

Create a component (the referenced branch and supplier must be available):

```json
{
  "name": "ESP32 Dev Board",
  "category": "Microcontroller",
  "quantity": 25,
  "unit_price": 520.0,
  "supplier": "TechSource",
  "branch": "Main Branch",
  "reorder_level": 5
}
```

Record a stock movement:

```json
{
  "movement_type": "STOCK_IN",
  "quantity": 10,
  "reason": "Initial delivery"
}
```

Create a purchase order:

```json
{
  "supplier_id": 1,
  "items": [
    {
      "component_id": 2,
      "ordered_quantity": 20
    }
  ]
}
```

Change a draft order to ordered:

```json
{
  "status": "ORDERED"
}
```

Record a delivery. `purchase_order_item_id` is the order-line ID, not the component ID. Use a new idempotency key for each distinct receiving operation:

```json
{
  "idempotency_key": "receiving-2026-12-21-001",
  "items": [
    {
      "purchase_order_item_id": 3,
      "received_quantity": 8
    }
  ]
}
```

Image upload uses multipart form data with a field named `file`, not a JSON body. Login and protected operations return useful HTTP status codes; clients should handle validation (`422`), unauthenticated (`401`), forbidden (`403`), conflict (`409`), and oversized upload (`413`) responses explicitly.

---

## 11. Demo Accounts

On a new development database, the application provisions the following accounts and sample components when `EIMS_SEED_DEMO_DATA=true`. This is the configuration default in `app/config.py`; an environment variable can override it. The checked-in `.env.example` sets it to `false` as a safer starting point, and local Python launchers do not automatically load `.env`.

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `Admin@12345` |
| Staff | `staff` | `Staff@12345` |

There is no Super Admin demo account. Existing legacy `eims-admin` demo accounts are deactivated at startup. Super Admin-only endpoints exist, but a Super Admin must be provisioned through a trusted administrative process before those endpoints can be used.

When demo seeding is disabled, use an existing account or provision users through an approved administrative process. Seeding runs only when a username named `admin` is not already present; it is not a mechanism for resetting passwords or recreating a deleted account.

On a new seeded database, the sample catalog includes Arduino Uno, ESP32 Dev Board, and 220 Ohm Resistor records, and the supplier/branch lists are initialized from those records. Seed data is for demonstration and test workflows only.

**Security note:** These are demonstration credentials. Change or disable them before any non-demo deployment. Set `EIMS_SEED_DEMO_DATA=false` in production and never expose the default credentials publicly.

---

## 12. Running Tests

Activate the virtual environment before executing the tests.

### Run the Complete Test Suite

```bash
pytest -q
```

### Run Unit Tests

```bash
pytest tests/unit tests/test_unit_services.py tests/test_unit_security.py -v
```

### Run Integration Tests

```bash
pytest tests/integration -v
```

### Run Security Tests

```bash
pytest tests/security -v
```

### Run System Availability Tests

```bash
pytest -q tests/integration/test_system_availability.py
```

### Run Scalability Tests

```bash
pytest -q tests/test_scalability.py
```

### Generate Code Coverage

The coverage commands require the optional `pytest-cov` package, which is not included in the pinned `requirements.txt`:

```bash
python -m pip install pytest-cov
```

Then run:

```bash
pytest --cov=app --cov-report=term-missing --cov-report=html:htmlcov --cov-report=xml:coverage.xml
```

### Generate Branch-Aware Coverage

```bash
pytest --cov=app --cov-branch --cov-report=term-missing --cov-report=html:branch_htmlcov
```

Open the generated HTML reports:

```powershell
start htmlcov/index.html
start branch_htmlcov/index.html
```

---

## 13. Sprint History

The project was developed incrementally through two development sprints.

| Sprint | Duration | Focus |
|---|---|---|
| Sprint 1 | October 19–25, 2026 | Core inventory functionality, dashboard, charts, low-stock alerts, and foundational application features |
| Sprint 2 | October 26–November 1, 2026 | Bug fixes, remaining SRS requirements, security and validation improvements, stock movement history, purchase order management, supplier and branch functionality, and documentation |

### Sprint Demonstrations

| Sprint | Demonstration |
|---|---|
| Sprint 1 | [View Sprint 1 Video](T9_Sprint1_Video.mp4) |
| Sprint 2 | [View Sprint 2 Video](T9_Sprint2_Video.mp4) |

---

## 14. Git and Collaboration Workflow

The original Team 9 project used GitHub for group collaboration. This post-submission continuation is maintained individually by Krishitha Kankanala in her personal repository.

The `main` branch is the integration branch for this continuation.

### Development Workflow

1. Create a feature branch.
2. Implement the assigned feature or fix.
3. Run relevant tests locally.
4. Commit changes using descriptive commit messages.
5. Push the feature branch.
6. Open a pull request targeting `main`.
7. Review changes and address feedback.
8. Merge approved changes into the integration branch.

### Example Branch Names

```text
feature/inventory-management
feature/authentication
feature/purchase-orders
feature/stock-movement-history
test/integration-coverage
fix/api-validation
docs/project-documentation
```

### Commit Message Examples

```text
feat(auth): add login and role middleware
feat(inventory): add component CRUD endpoints
feat(inventory): generate unique SKUs
feat(purchase-orders): add partial receiving
test(inventory): add CRUD integration coverage
test(reports): cover monthly system availability
fix(frontend): correct initialization order
docs: update project documentation
ci: configure GitHub Actions workflow
```

---

## 15. Repository Structure

The repository is organized into application source code, tests, documentation, configuration, and supporting assets.

```text
Electronics-Store-Inventory-Management-System/
├── app/
│   ├── monitoring/            # Availability checks and monitoring services
│   ├── routers/auth.py        # Login, logout, current-user, and user APIs
│   ├── bootstrap.py           # Schema initialization and optional demo data
│   ├── change_log.py          # Persisted, structured change tracking
│   ├── config.py              # Environment-based configuration
│   ├── db.py                  # SQLAlchemy engine, session, and base model
│   ├── main.py                # FastAPI app, page routes, and application APIs
│   ├── models.py              # SQLAlchemy persistence models
│   ├── repositories.py        # Database read/write operations
│   ├── schemas.py              # Pydantic request/response validation
│   ├── security.py             # Password hashing, JWT, and role dependencies
│   └── services.py             # Shared domain rules such as stock status
├── frontend/
│   ├── api.js                  # Same-origin API request helper
│   ├── app.js                  # Frontend behavior, page logic, and tour
│   ├── index.html               # Shared application shell and page markup
│   └── style.css                # Responsive, light, and dark theme styles
├── migrations/                 # Alembic migration environment and revisions
├── backend/                     # Earlier domain services referenced by focused tests
├── docs/
│   ├── reports/                 # Historical test and coverage reports
│   ├── screenshots/             # Database-validation screenshots
│   ├── 9_SRS_updated.pdf
│   ├── 9_SAD_updated.pdf
│   ├── 9_TestPlan_updated.pdf
│   ├── UML_diagram.png
│   ├── API.md
│   └── ARCHITECTURE.md
├── tests/
│   ├── integration/             # Database-backed API feature tests
│   ├── security/                # Authentication, authorization, and input tests
│   ├── unit/                    # Focused domain and report tests
│   └── ...                      # Root-level test modules
├── .github/
│   └── workflows/ci.yml          # GitHub Actions test workflow
├── uploads/components/           # Runtime component-image files
├── .env.example                  # Example environment settings
├── Dockerfile
├── docker-compose.yml
├── alembic.ini
├── POST_SUBMISSION_CHANGELOG.md
├── change_history.csv
├── T9_Sprint1_Video.mp4
├── T9_Sprint2_Video.mp4
├── requirements.txt
├── run_local.py
├── run_https.py
└── README.md
```

---

## 16. Detailed User Guide and Workflows

This section describes the normal browser workflows. The exact controls visible to each user depend on their assigned role.

### 16.1 Opening and Navigating the Workspace

1. Start the server using `python run_local.py`.
2. Open `http://127.0.0.1:8000` and sign in with a provisioned account.
3. Use the main navigation to move between Overview, Inventory, Purchase Orders, Reports, and Activity Logs. Reports and Activity Logs are hidden from roles that cannot access those pages.
4. Use the theme control in the header to switch between light and dark themes. The preference is saved in browser storage.
5. Use the logout control when finished. Protected APIs remain responsible for enforcing access even when a control is hidden in the browser.

### 16.2 Overview

Overview is an explanatory booklet rather than a quick-action dashboard. Its sections introduce:

- **Inventory:** catalog search, filters, stock levels, branches, suppliers, and item records.
- **Purchase Orders:** supplier orders, ordered quantities, deliveries, and receipt history.
- **Reports:** stock availability and report exports.
- **Recent Activity:** the latest recorded changes across supported inventory and ordering actions.

Select **Take a tour of the website** to start a guided walkthrough. The Recent Activity list is refreshed when the page becomes visible, after supported mutations, and periodically while it remains open.

### 16.3 Inventory

The Inventory page is organized into controls, summaries, charts, and the component table.

#### Search and suggestions

- Search by component name, SKU, or category.
- Select a suggestion to open the corresponding component details.
- Suggestions display the component's name, SKU, category, supplier, branch, quantity, and unit price.
- Use Arrow Down to focus the first suggestion, Enter to apply the search, and Escape to close the suggestion list.
- Search results work together with the selected filters and sorting.
- While searching, matching component rows remain visible while unrelated charts, low-stock alerts, filters, and management controls are hidden.

#### Filters and sorting

Expand **Filters & sorting** to filter by category, supplier, branch, and stock status. Sort options include name, quantity, and unit price; date-added sorting is limited to Admin and Super Admin. Use **Clear all** to reset the search and filters, or **Refresh** to fetch the latest inventory data.

#### Summary and charts

- **Total components** counts active components.
- **Stock value** is the sum of `quantity × unit_price` for active components.
- **Low stock items** counts components at or below their reorder threshold, excluding items with zero quantity from the Low Stock category.
- **Low-stock alert** lists affected items and offers a shortcut to filter the inventory to those items.
- **Stock by category** compares quantities held in each category.
- **Stock added over time** visualizes recorded inventory additions.

#### Component table and details

The table shows SKU, name, category, quantity, unit price, supplier, branch, reorder level, stock status, and available actions. Open a component to see its complete record and movement history. Authorized users can edit supported fields, update images, record stock movements, or deactivate the component.

Images must be valid PNG, JPEG, or WebP files no larger than 5 MB. They are stored as files under `uploads/components/`; the database stores the image reference.

#### Stock status

The status calculation is deterministic:

| Condition | Display status |
|---|---|
| Quantity is exactly `0` | Out of Stock |
| Quantity is greater than `0` and less than or equal to the reorder level | Low Stock |
| Quantity is greater than the reorder level | In Stock |

The reorder level is a per-component threshold. A zero reorder level is allowed; an item with zero quantity is still Out of Stock.

### 16.4 Suppliers and Branches

Suppliers and branches are managed from the Inventory workspace by Manager, Admin, or Super Admin users.

- Supplier names are trimmed and duplicate names are rejected case-insensitively.
- Branch names are trimmed and duplicate names are rejected case-insensitively.
- Components reference a supplier and a branch.
- The default branch is **Main Branch**. Select a different branch when creating or editing an item if stock is held elsewhere.
- The supplier catalog with persistent IDs is used for purchase-order creation; the simpler supplier-name list is used by inventory filters.

### 16.5 Purchase Orders

The Purchase Orders page displays order cards, supplier, order number, creation date, status, line items, ordered and received quantities, outstanding quantities, and receipt history.

#### Create and place an order

1. Select **Create purchase order** (Manager+).
2. Choose a supplier.
3. Add one or more components and enter a positive whole-number quantity for each.
4. Submit the order. The order starts as `DRAFT`.
5. Change the status to `ORDERED` when it has been placed with the supplier.

The same component cannot appear more than once in a single order. Only active components and existing suppliers can be selected. The status endpoint accepts `DRAFT`, `ORDERED`, or `CANCELLED`; receiving a delivery automatically sets `PARTIALLY_RECEIVED` or `RECEIVED`.

#### Record a delivery

1. Open an order that is eligible to receive stock.
2. Enter the quantities received for its order lines.
3. Submit the receipt.
4. The received quantities are added to inventory, the line's received total is incremented, a receipt record is stored, and a stock-in movement is recorded.

Deliveries can be partial. A received quantity cannot exceed the outstanding amount. The order becomes `PARTIALLY_RECEIVED` until all quantities arrive, then `RECEIVED`. A unique idempotency key prevents the same receiving operation from being applied twice.

`DRAFT` and `CANCELLED` orders cannot receive stock. A fully `RECEIVED` or `CANCELLED` order cannot be modified. An order with any received quantity cannot be cancelled.

### 16.6 Reports

The Reports page is available to Admin and Super Admin users.

#### Stock Availability

- Read the current set of active components and their stock statuses.
- Filter results to In Stock, Low Stock, or Out of Stock.
- Export the same filtered result to PDF, Excel, or CSV.
- Export files are generated on demand; they are not saved as report records in the database.

#### Monthly System Availability API

`GET /api/reports/system-availability?year=YYYY&month=MM` returns monitoring information for a selected month. It considers recorded availability checks, downtime incidents, scheduled maintenance, and monitoring coverage. The configured comparison target is 99.5%. When coverage is missing or incomplete, the API reports that limitation instead of claiming a definitive percentage. This API is Manager+; it is distinct from the browser's stock-availability Reports page.

### 16.7 Activity Logs and History

- **Recent Activity** on Overview is a concise feed of the five latest change-log records.
- **Operational change history** in Activity Logs includes the actor, action, record, timestamp, and change details.
- **User action log** records sign-ins and account-management events and is restricted to Super Admin.
- **Stock movement history** is attached to each component and captures the movement type, quantity, reason, timestamp, and actor role.
- **Purchase order receipts** provide the per-delivery record for received quantities.

The Activity Logs page refreshes its visible data periodically and when requested. A supported write operation also refreshes the activity view when it is open.

### 16.8 Guided Tour and Page Help

From Overview, start the tour and use **Previous**, **Next**, **Skip**, or the close button. The tour highlights the relevant interface component, displays progress, and returns to Overview when completed or exited. It explains the Inventory, Purchase Orders, and Reports components, with management steps filtered by role. Escape exits the tour; Tab and Shift+Tab keep keyboard focus within its controls. On supported pages, use the floating **Need help?** control for a short guide to that page.

### 16.9 Common End-to-End Tasks

#### Add an item and establish its stock level

1. Create or select a supplier and branch.
2. Add the component with a name, category, starting quantity, unit price, supplier, branch, and reorder level.
3. Confirm its generated SKU and initial stock status in the table.
4. Optionally upload an image and review the component details.

#### Replenish an item

1. Use the low-stock alert or filter to identify items to replenish.
2. Create a purchase order with the supplier and requested quantities.
3. Mark the order `ORDERED` after sending it to the supplier.
4. Record each delivery as it arrives; partial deliveries are supported.
5. Confirm the inventory quantity and receipt history after each delivery.

#### Record a stock correction or sale

1. Open the component details.
2. Choose Stock In or Stock Out.
3. Enter a positive quantity and a clear reason.
4. Confirm the updated quantity and the new movement history entry.

#### Review and share stock status

1. Open Reports as an Admin or Super Admin.
2. Select an optional stock-status filter.
3. Review the matching components.
4. Export the filtered result in the required format.

---

## 17. Role and Permission Matrix

The frontend hides controls that are not available to the current role, but the backend independently checks permissions on every protected endpoint.

| Capability | Staff | Manager | Admin | Super Admin |
|---|---:|---:|---:|---:|
| View/search/filter inventory and component details | Yes | Yes | Yes | Yes |
| View stock movement history | Yes | Yes | Yes | Yes |
| Create, edit, or deactivate components | No | Yes | Yes | Yes |
| Record stock-in or stock-out movements | No | Yes | Yes | Yes |
| Upload, replace, or remove component images | No | Yes | Yes | Yes |
| View and filter suppliers and branches | Yes | Yes | Yes | Yes |
| Create suppliers or branches | No | Yes | Yes | Yes |
| View purchase orders and receipt history | Yes | Yes | Yes | Yes |
| Create orders, change order status, or receive stock | No | Yes | Yes | Yes |
| Open the stock-availability Reports page or export it | No | No | Yes | Yes |
| Use the system-availability API | No | Yes | Yes | Yes |
| View operational audit and change logs | No | Yes | Yes | Yes |
| View user-action logs | No | No | No | Yes |
| List or create supported user accounts | No | No | No | Yes |
| Sort inventory by date added | No | No | Yes | Yes |

Roles in the API are `STAFF`, `MANAGER`, `ADMIN`, and `SUPER_ADMIN`. The Super Admin role is not seeded as a demo account. User creation through `/api/users` is Super Admin-only and supports creating Admin, Manager, or Staff accounts.

The user-creation schema requires a username from 3 to 80 characters, a password from 8 to 128 characters, and one of the supported roles `ADMIN`, `MANAGER`, or `STAFF`.

---

## 18. Configuration Reference

Configuration is read from environment variables when `app.config` is imported. Restart the process after changing these values.

| Variable | Default | Description |
|---|---|---|
| `EIMS_ENVIRONMENT` | `development` | Deployment mode. Production requires an explicit secret key of at least 32 characters. |
| `EIMS_DATABASE_URL` | `sqlite:///./eims.db` | SQLAlchemy database URL. Supports SQLite and PostgreSQL via `psycopg`. |
| `EIMS_SECRET_KEY` | Development-only fallback outside production | JWT signing secret. Required in production; changing it invalidates issued tokens. |
| `EIMS_ACCESS_TOKEN_MINUTES` | `30` | JWT token expiration period in minutes. |
| `EIMS_SESSION_IDLE_TIMEOUT_MINUTES` | `15` | Maximum inactivity duration before a protected request is rejected. |
| `EIMS_ENFORCE_HTTPS` | `true` in config | Redirect HTTP requests to HTTPS. `run_local.py` sets this to `false` only when it is not already set. |
| `EIMS_COOKIE_SECURE` | `false` outside production; `true` in production | Adds the Secure attribute to the session cookie. Enable for HTTPS deployments. |
| `EIMS_CORS_ALLOWED_ORIGINS` | `http://127.0.0.1:8000,http://localhost:8000` | Comma-separated CORS origins. |
| `EIMS_CHANGE_LOG_CSV` | `<repository-root>/change_history.csv` | Destination for the CSV copy of change history. |
| `EIMS_SEED_DEMO_DATA` | `true` | Provision demo users and sample inventory on a new database when enabled. |
| `EIMS_HOST` | `0.0.0.0` | Bind address used by `run_https.py`. |
| `EIMS_PORT` | `8443` | Port used by `run_https.py`. |
| `EIMS_TLS_CERTFILE` | None | TLS certificate path; required by `run_https.py`. |
| `EIMS_TLS_KEYFILE` | None | TLS private-key path; required by `run_https.py`. |

### Local PowerShell example

`run_local.py` is the recommended HTTP development launcher. To explicitly select a local database and demo seeding:

```powershell
$env:EIMS_ENVIRONMENT = "development"
$env:EIMS_DATABASE_URL = "sqlite:///./eims.db"
$env:EIMS_ENFORCE_HTTPS = "false"
$env:EIMS_COOKIE_SECURE = "false"
$env:EIMS_SEED_DEMO_DATA = "true"
python run_local.py
```

### Production configuration checklist

- Set `EIMS_ENVIRONMENT=production`.
- Generate and securely store a unique `EIMS_SECRET_KEY` of at least 32 characters.
- Set a production database URL and verify connectivity before exposing the service.
- Set `EIMS_SEED_DEMO_DATA=false`.
- Set `EIMS_COOKIE_SECURE=true` and serve the browser over HTTPS.
- Restrict `EIMS_CORS_ALLOWED_ORIGINS` to the actual trusted front-end origins.
- Provide durable storage and backups for the database, uploaded component images, and change-history data.
- Keep secrets, TLS private keys, and database credentials out of Git.

Generate a candidate secret locally with Python, then store it in your deployment's secret manager rather than committing it:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

---

## 19. Data Model and Business Rules

### 19.1 Main Records

| Record | Purpose |
|---|---|
| `User` | Username, password hash, role, active state, login-failure count, lockout time, and last activity. |
| `Component` | SKU, name, category, quantity, unit price, supplier, branch, reorder level, image reference, active state, and timestamps. |
| `Supplier` | Normalized supplier catalog entry used by purchase orders and component management. |
| `Branch` | Normalized stock-location name. |
| `PurchaseOrder` | Order number, supplier, status, creation date, and creator. |
| `PurchaseOrderItem` | Component, ordered quantity, and quantity received to date. |
| `PurchaseOrderReceipt` | A delivery event for an order line, including receiver and idempotency key. |
| `StockMovement` | Stock-in/out event with quantity, reason, component, timestamp, and actor. |
| `AuditLog` | Component-level audit records for supported operations. |
| `ChangeLog` | Structured before/after or event details for inventory, catalog, and order changes. |
| `UserActionLog` | Login and account-management activity. |
| `AvailabilityCheck` | Monitoring check result, response time, and optional error message. |
| `DowntimeIncident` | Start/end time and optional reason for a recorded service interruption. |
| `MaintenanceWindow` | Scheduled maintenance interval. |

### 19.2 Validation and Stock Rules

- Component name, category, supplier, and branch are trimmed and cannot be blank.
- Quantity, reorder level, and unit price cannot be negative.
- Stock movement quantity must be greater than zero; its reason must be non-empty.
- Stock-out is rejected when it would make quantity negative.
- A component with quantity zero is Out of Stock. Positive quantity at or below reorder level is Low Stock; quantity above the threshold is In Stock.
- Component deletion deactivates the record rather than removing its historical relationships.
- Inactive components are excluded from active inventory and availability reporting.
- A purchase order must contain at least one item, each ordered quantity must be positive, and duplicate component lines are rejected.
- Receiving is limited to the remaining outstanding quantity and updates the item, component inventory, receipt history, and stock movement within the same database transaction.
- Duplicate receipt requests are rejected using idempotency keys.

### 19.3 Persistence and File Storage

The relational database is the source of truth for users, inventory, suppliers, branches, orders, stock movements, and logs. SQLite is the local default; PostgreSQL is supported by SQLAlchemy and the installed psycopg driver.

Uploaded images are separate files. The database stores their URL, while the actual file is stored under `uploads/components/`. Back up both the database and this directory to preserve complete component records.

Change history is persisted in the database and appended to a CSV file. The CSV path can be changed with `EIMS_CHANGE_LOG_CSV`. Place the CSV in persistent storage if it must survive container replacement.

---

## 20. Deployment, Operations, and Troubleshooting

### 20.1 Docker Compose

The repository includes a Docker image and Compose service. Compose expects a root `.env` file because `docker-compose.yml` declares it as an environment file.

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

**macOS/Linux:**

```bash
cp .env.example .env
```

Edit `.env` before starting the service. In particular, review the environment mode, secret key, and demo-seeding setting.

1. Set a suitable `EIMS_SECRET_KEY`; do not keep the placeholder value for a shared deployment.
2. Set `EIMS_SEED_DEMO_DATA` according to whether demo accounts should be created.
3. Start the service:

```powershell
docker compose up --build -d
docker compose ps
docker compose logs -f eims
```

The service is published on port `8000`. The Compose file stores SQLite data in the named volume `eims-data` and component images in `eims-uploads`. Stopping containers with `docker compose down` preserves named volumes. **Do not use `docker compose down -v` unless you intend to delete those volumes and their data.**

The Compose setup is a convenient containerized deployment example, not a complete production security configuration. It runs the application on HTTP; place it behind a correctly configured TLS reverse proxy or configure an HTTPS deployment before exposing it publicly.

### 20.2 Data Protection and Maintenance

- Back up the database and uploaded images on a schedule.
- Include `change_history.csv` if the CSV audit copy is part of your retention requirements.
- Test restoration, not only backup creation.
- Keep the database URL stable between process restarts.
- Review application and reverse-proxy logs for failed requests and readiness errors.
- Keep dependencies, TLS certificates, and secret rotation procedures maintained.
- Treat the documented demo credentials and all local development data as non-production.

### 20.3 Troubleshooting

| Symptom | Likely cause | What to check |
|---|---|---|
| The browser cannot connect | The server is not running or the URL/port is wrong | Start `python run_local.py`; open `http://127.0.0.1:8000`; check `GET /health`. |
| The app redirects from HTTP to HTTPS locally | `EIMS_ENFORCE_HTTPS` is set to `true` in the shell | Set it to `false` before starting `run_local.py`, then restart the process. |
| Port `8000` is already in use | Another server is bound to the port | Stop the intended conflicting process or configure a separate launcher/port; `run_local.py` currently uses port `8000`. |
| Sign-in is rejected | Wrong credentials, inactive account, lockout, or a different database | Check the selected database and account state. Three consecutive failed attempts trigger a 14-hour lockout. |
| A signed-in browser is asked to sign in again | Token expiry, idle timeout, changed secret, or cookie not sent | Check `EIMS_ACCESS_TOKEN_MINUTES`, `EIMS_SESSION_IDLE_TIMEOUT_MINUTES`, `EIMS_SECRET_KEY`, `EIMS_COOKIE_SECURE`, HTTPS, and that the browser uses the same hostname consistently. |
| Data appears to have disappeared | The process is using a different database URL or working directory | Check `EIMS_DATABASE_URL`; relative SQLite URLs resolve from the process working directory. |
| Demo accounts are missing | Seeding is disabled or an `admin` account already exists | Check `EIMS_SEED_DEMO_DATA`. Seeding does not reset existing users or passwords. |
| A user receives HTTP `403` | The authenticated role cannot perform the requested operation | Check the role matrix and use an authorized Manager/Admin/Super Admin account as appropriate. |
| Image upload is rejected | Unsupported MIME/content, empty file, or size above 5 MB | Use a valid PNG, JPEG, or WebP image smaller than or equal to 5 MB. |
| PostgreSQL connection fails | Invalid URL, unavailable database, credentials, or driver configuration | Verify PostgreSQL is reachable and `EIMS_DATABASE_URL` uses `postgresql+psycopg://...`. URL-encode special characters in credentials. |
| Availability report says coverage is incomplete | Monitoring checks do not cover the full selected reporting period | Review recorded checks, downtime incidents, and maintenance windows; do not interpret an incomplete period as a final availability percentage. |

### 20.4 Useful Commands

```powershell
# Start the local development server
python run_local.py

# Check whether the API process is responding
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8000/health

# Check database readiness
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8000/ready

# Run the full automated test suite
pytest -q

# Start the Docker Compose service
docker compose up --build -d
```

---

## 21. Future Scope

Potential future enhancements include:

- Expanded inventory analytics and reporting.
- Additional dashboard visualizations.
- Advanced supplier and purchase order analytics.
- More comprehensive monitoring and availability tracking.
- Further security hardening.
- Additional automated test scenarios.
- Performance optimization and scalability improvements.

---

## 22. Project Information

**Project:** Electronics Store Inventory Management System (EIMS)  
- **Original project:** Team 9 Software Engineering group project
- **Current continuation and maintainer:** Krishitha Kankanala
- **Institution:** PES University
- **Application version:** 1.1.0

**Personal continuation repository:** [Electronics-Store-Inventory-Management-System](https://github.com/krista9669/Electronics-Store-Inventory-Management-System)

The original application was developed collaboratively by Team 9. This repository documents and hosts Krishitha's individual continuation and post-submission updates.
