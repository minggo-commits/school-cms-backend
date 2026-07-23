# School CMS

A multi-tenant School Content Management System built with FastAPI, designed to serve multiple schools from a single deployment with complete data isolation.

## Overview

School CMS is a backend API that enables schools to manage their student and teacher profiles within a secure, tenant-isolated environment. Each school (tenant) operates independently with its own data, users, and access controls. The system provides JWT-based authentication with role-based authorization, ensuring that users can only access data belonging to their school.

## Features

- **Multi-Tenant Architecture** - Complete data isolation between schools using tenant IDs scoped at the database and JWT level.
- **Authentication & Authorization** - JWT-based login with role-based access control (admin, teacher).
- **Student Management** - Create and list student profiles with NISN (National Student Identification Number) validation.
- **Teacher Management** - Create, list, and delete teacher profiles.
- **Tenant Management** - Register and manage schools within the platform.
- **Docker Support** - Containerized deployment for easy setup and scaling.

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Framework | FastAPI |
| ORM | SQLAlchemy |
| Database | SQLite |
| Authentication | JWT (pyjwt) |
| Password Hashing | bcrypt via passlib |
| Validation | Pydantic v2 |
| Containerization | Docker & Docker Compose |

## Project Structure

```
school-cms/
├── api/
│   └── router.py                  # Central API router
├── core/
│   ├── config.py                  # Application settings & environment config
│   ├── database.py                # SQLAlchemy engine & session setup
│   └── exception_handlers.py      # Global exception handlers
├── modules/
│   ├── auth/                      # Authentication module
│   │   ├── dependencies.py        # JWT dependency & role checker
│   │   ├── models.py              # User database model
│   │   ├── router.py              # Register & login endpoints
│   │   ├── schemas.py             # Pydantic request/response schemas
│   │   └── security.py            # Password hashing & JWT utilities
│   ├── student/                   # Student management module
│   │   ├── exceptions.py          # Custom exceptions
│   │   ├── models.py              # Student database model
│   │   ├── repository.py          # Data access layer
│   │   ├── router.py              # Student CRUD endpoints
│   │   ├── schemas.py             # Pydantic request/response schemas
│   │   └── service.py             # Business logic layer
│   ├── teacher/                   # Teacher management module
│   │   ├── models.py              # Teacher database model
│   │   ├── repository.py          # Data access layer
│   │   ├── router.py              # Teacher CRUD endpoints
│   │   ├── schemas.py             # Pydantic request/response schemas
│   │   └── service.py             # Business logic layer
│   └── tenant/                    # Tenant/School management module
│       ├── models.py              # Tenant database model
│       ├── repository.py          # Data access layer
│       ├── router.py              # Tenant registration endpoints
│       └── schemas.py             # Pydantic request/response schemas
├── main.py                        # Application entry point
├── Dockerfile                     # Docker build configuration
├── docker-compose.yml             # Docker Compose configuration
└── requirements.txt               # Python dependencies
```

## API Endpoints

### Tenant Management

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/tenants` | Register a new school | No |

### Authentication

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/auth/register` | Register a user | No |
| POST | `/api/auth/login` | Login and receive JWT | No |

### Student Management

| Method | Endpoint | Description | Auth Required | Role |
|--------|----------|-------------|---------------|------|
| GET | `/api/students` | List all students | Yes | admin, teacher |
| POST | `/api/students` | Create a student profile | Yes | admin |

### Teacher Management

| Method | Endpoint | Description | Auth Required | Role |
|--------|----------|-------------|---------------|------|
| GET | `/api/teachers` | List all teachers | Yes | admin |
| POST | `/api/teachers` | Create a teacher profile | Yes | admin |
| DELETE | `/api/teachers/{teacher_id}` | Delete a teacher | Yes | admin |

## Getting Started

### Prerequisites

- Python 3.12+
- Docker (optional, for containerized setup)

### Local Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-org/school-cms.git
   cd school-cms
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   Create a `.env` file in the project root:

   ```env
   DATABASE_URL=sqlite:///./school_multitenant.db
   JWT_SECRET_KEY=your-secret-key-here
   JWT_ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=60
   ```

5. **Run the server**

   ```bash
   uvicorn main:app --reload
   ```

   The API will be available at `http://localhost:8000`.

### Docker Setup

```bash
docker-compose up --build
```

The API will be available at `http://localhost:8000`.

### Interactive API Documentation

Once the server is running, visit:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Usage Guide

### 1. Register a School (Tenant)

```bash
curl -X POST http://localhost:8000/api/tenants \
  -H "Content-Type: application/json" \
  -d '{"id": "smpn1", "name": "SMP Negeri 1 Jakarta", "plan": "free"}'
```

### 2. Register an Admin User

```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -H "X-Tenant-ID: smpn1" \
  -d '{"username": "admin", "password": "securepass", "role": "admin"}'
```

### 3. Login

```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -H "X-Tenant-ID: smpn1" \
  -d '{"username": "admin", "password": "securepass"}'
```

### 4. Use the Access Token

All subsequent requests require the `X-Tenant-ID` header and a `Bearer` token in the `Authorization` header:

```bash
curl -X GET http://localhost:8000/api/students \
  -H "X-Tenant-ID: smpn1" \
  -H "Authorization: Bearer <your-token>"
```

## Architecture

### Multi-Tenancy

The system implements a shared-database, shared-schema multi-tenancy pattern. Each row in every data table is scoped by a `tenant_id` foreign key referencing the `tenants` table. The JWT token embeds the user's `tenant_id`, and the `TenantRoleChecker` dependency enforces that the token's tenant matches the `X-Tenant-ID` header on every request, preventing cross-tenant data access.

### Authorization Flow

1. User authenticates with username, password, and tenant ID.
2. Server returns a JWT containing `sub` (username), `tenant_id`, and `role`.
3. Protected endpoints decode the JWT, verify the `tenant_id` matches the `X-Tenant-ID` header, and check the role against the endpoint's allowed roles.

## Security

- Passwords are hashed using bcrypt via the passlib library.
- JWT tokens include tenant context to prevent cross-tenant data leakage.
- Role-based access control restricts operations to authorized user roles.
- HTTP Bearer token authentication for all protected endpoints.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
