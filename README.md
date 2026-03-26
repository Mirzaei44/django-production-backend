# Django Production Backend

This project implements a production-style backend, covering authentication, authorization, background processing, caching, rate limiting, API documentation, health checks, and a containerized deployment setup with Nginx and Gunicorn..

---

## Table of Contents

- [Project Goal](#project-goal)
- [What This Project Demonstrates](#what-this-project-demonstrates)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Request Flow](#request-flow)
- [Core Features](#core-features)
- [Project Structure](#project-structure)
- [Domain Design](#domain-design)
- [Authentication and Authorization](#authentication-and-authorization)
- [Asynchronous Tasks](#asynchronous-tasks)
- [Caching](#caching)
- [Rate Limiting](#rate-limiting)
- [Validation and Error Handling](#validation-and-error-handling)
- [Health Check](#health-check)
- [API Documentation](#api-documentation)
- [Static Files](#static-files)
- [Environment Variables](#environment-variables)
- [How to Run the Project](#how-to-run-the-project)
- [Running with Docker](#running-with-docker)
- [Database Migrations](#database-migrations)
- [Seed Fake Data](#seed-fake-data)
- [Run Tests](#run-tests)
- [API Endpoints](#api-endpoints)
- [Production Notes](#production-notes)
- [Current Scope and Intent](#current-scope-and-intent)
- [Future Improvements](#future-improvements)

---

## Project Goal

The goal of this repository is to showcase a backend that is structured and deployed the way modern backend services are commonly built:

- Django + DRF for API development
- PostgreSQL as the relational database
- Redis for caching and queueing
- Celery for background task processing
- Gunicorn as the application server
- Nginx as the reverse proxy
- Docker Compose for container orchestration
- Swagger/OpenAPI for API documentation
- Pytest for test execution

This project is intended to demonstrate backend engineering skill, architecture awareness, and production-style thinking.

---

## What This Project Demonstrates

This repository demonstrates:

- clean separation between views, serializers, services, and models
- a custom user model with email-based authentication
- JWT authentication flow
- product and order business domains
- asynchronous task execution with Celery
- Redis-backed caching
- DRF throttling and API protection
- environment-driven configuration
- Dockerized local and deployment-like workflow
- Nginx + Gunicorn request routing
- health checks for runtime visibility
- fake data generation for testing and demonstration
- automated API tests with pytest

---

## Tech Stack

### Backend
- Django
- Django REST Framework

### Database
- PostgreSQL

### Cache / Queue
- Redis

### Async Processing
- Celery

### Deployment Stack
- Docker
- Docker Compose
- Gunicorn
- Nginx

### API Documentation
- drf-spectacular / Swagger

### Testing
- pytest
- pytest-django
- factory_boy

### Supporting Tools
- Faker
- django-filter
- django-cors-headers

---

## Architecture

This project follows a service-oriented internal structure.

Instead of placing all business logic in views or serializers, business rules are moved into dedicated service classes.

High-level flow:

```text
View -> Serializer -> Service -> Model -> Database

This keeps responsibilities separated:
	•	Views handle HTTP concerns
	•	Serializers validate and shape data
	•	Services contain business logic
	•	Models define persistence rules and data structure

This makes the codebase easier to reason about, test, maintain, and extend.

⸻

Request Flow

The deployment-style runtime request flow is:

Client
-> Nginx
-> Gunicorn
-> Django URL routing
-> View
-> Serializer
-> Service layer
-> Model / Database
-> JSON response

Background processing flow:

Django
-> Celery task dispatch
-> Redis broker
-> Celery worker
-> background task execution


⸻

Core Features

API Foundation
	•	Django REST API
	•	JSON request/response
	•	modular app structure

Auth and Access Control
	•	custom user model
	•	email-based login
	•	JWT access and refresh tokens
	•	authenticated endpoints
	•	owner-based authorization for protected resources

Product Domain
	•	create product
	•	list products
	•	retrieve product
	•	update product
	•	delete product
	•	pagination
	•	filtering
	•	search
	•	ordering

Order Domain
	•	create order
	•	list current user’s orders
	•	automatic total price calculation
	•	order creation validation
	•	async task triggered on order creation

Performance and Reliability
	•	Redis caching for product list
	•	DRF rate limiting
	•	health check endpoint
	•	Dockerized runtime

Developer Experience
	•	Swagger/OpenAPI docs
	•	seed command for fake product generation
	•	pytest suite
	•	docker-based startup workflow

⸻

Project Structure

django-production-backend/
├── config/                    # project settings, urls, wsgi, celery config
├── core/                      # shared utilities and exception handling
├── health/                    # health check endpoint
├── nginx/                     # nginx configuration
├── orders/                    # order domain
│   ├── services/
│   └── tasks.py
├── products/                  # product domain
│   ├── management/commands/   # fake data seeding command
│   ├── services/
│   └── tasks.py
├── users/                     # authentication and user domain
│   ├── services/
│   └── tests/
├── logs/                      # application logs
├── Dockerfile
├── docker-compose.yml
├── gunicorn.conf.py
├── manage.py
├── pytest.ini
├── requirements.txt
└── README.md


⸻

Domain Design

Users

The project uses a custom user model and authenticates users using email instead of username.

Products

Products belong to users and include:
	•	name
	•	description
	•	price
	•	active status
	•	timestamps

Orders

Orders belong to users and reference products. They include:
	•	product
	•	quantity
	•	total price
	•	status
	•	timestamp

The order total is calculated from product price and quantity at creation time.

⸻

Authentication and Authorization

Authentication

JWT-based authentication is implemented using DRF SimpleJWT.

Supported flows:
	•	register
	•	login
	•	token refresh

Authorization

Protected endpoints require authentication.

For products, owner-based authorization is enforced for write operations so that users can only modify resources they own.

⸻

Asynchronous Tasks

Celery is configured with Redis and a dedicated worker service.

The project includes background tasks for:
	•	product creation event logging
	•	order creation event logging

These tasks are intentionally simple and designed to demonstrate async integration clearly and cleanly.

⸻

Caching

Redis is used as a cache backend.

The product list endpoint uses caching with cache invalidation on:
	•	product create
	•	product update
	•	product delete

This demonstrates the pattern of caching a read-heavy endpoint while keeping cache consistency manageable.

⸻

Rate Limiting

DRF throttling is enabled to protect the API from abuse.

Configured throttles:
	•	anonymous user throttle
	•	authenticated user throttle

This provides basic request-rate protection suitable for a production-style sample backend.

⸻

Validation and Error Handling

Validation is handled in multiple layers.

Serializer validation

Used for API input validation and clean request feedback.

Model validation

Used to protect integrity at the model level.

Custom exception handler

API errors are normalized into a consistent response structure.

Example error format:

{
  "success": false,
  "errors": {
    "field_name": [
      "Error message"
    ]
  }
}


⸻

Health Check

A dedicated health endpoint is included:

GET /health/

It verifies application availability and database connectivity.

Example response:

{
  "status": "ok",
  "database": "connected"
}

This is useful for:
	•	uptime checks
	•	container health verification
	•	load balancer health probing
	•	operational visibility

⸻

API Documentation

Swagger/OpenAPI documentation is available through drf-spectacular.

Interactive documentation endpoint:

/api/docs/

Schema endpoint:

/api/schema/

This allows:
	•	endpoint exploration
	•	payload inspection
	•	quick API testing
	•	easier integration for frontend or external clients

⸻

Static Files

Static files are collected with Django collectstatic and served through Nginx.

This is configured in a deployment-style way using:
	•	STATIC_ROOT
	•	shared Docker volume
	•	Nginx /static/ route

This setup is closer to real deployment behavior than relying on Django development static serving.

⸻

Environment Variables

Configuration is environment-driven.

Typical variables include:

DEBUG=False
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=127.0.0.1,localhost

DB_NAME=probackend
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=db
DB_PORT=5432

REDIS_URL=redis://redis:6379/0
CELERY_BROKER_URL=redis://redis:6379/0
CELERY_RESULT_BACKEND=redis://redis:6379/0

SECURE_SSL_REDIRECT=False
SESSION_COOKIE_SECURE=False
CSRF_COOKIE_SECURE=False
CORS_ALLOW_ALL_ORIGINS=True

See .env.example for the project template.

⸻

How to Run the Project

You can run the project with Docker Compose, which is the recommended way.

The app stack includes:
	•	web
	•	worker
	•	db
	•	redis
	•	nginx

This gives a close-to-deployment local setup.

⸻

Running with Docker

1. Clone the repository

git clone https://github.com/Mirzaei44/django-production-backend.git
cd django-production-backend

2. Create environment file

cp .env.example .env

Then update .env as needed.

3. Build and start services

docker compose up --build

If your local setup maps Nginx to port 8080, access the app using:

http://127.0.0.1:8080/


⸻

Database Migrations

If migrations do not run automatically in your workflow, run them manually:

docker compose exec web python manage.py migrate

Optional superuser creation:

docker compose exec web python manage.py createsuperuser


⸻

Seed Fake Data

This project includes a management command to generate fake product data.

Example:

docker compose exec web python manage.py seed_products --count 30

This is useful for:
	•	testing pagination
	•	testing filtering and ordering
	•	demoing the API
	•	populating the UI quickly

⸻

Run Tests

The project uses pytest.

Run tests with:

pytest

Or with more detail:

pytest -v

Test coverage includes key auth and product API flows.

⸻

API Endpoints

Authentication

Register

POST /api/v1/auth/register/

Login

POST /api/v1/auth/login/

Refresh token

POST /api/v1/auth/refresh/


⸻

Products

List products

GET /api/v1/products/

Create product

POST /api/v1/products/

Retrieve product

GET /api/v1/products/{id}/

Update product

PATCH /api/v1/products/{id}/

Delete product

DELETE /api/v1/products/{id}/

Supported query params
	•	page
	•	search
	•	ordering
	•	is_active

⸻

Orders

List current user’s orders

GET /api/v1/orders/

Create order

POST /api/v1/orders/

Example payload:

{
  "product_id": 3,
  "quantity": 2
}

Example response:

{
  "id": 1,
  "product_id": 3,
  "product_name": "Monitor",
  "quantity": 2,
  "total_price": "1000.00",
  "status": "pending",
  "created_at": "2026-03-26T14:23:27.994831Z"
}


⸻

Production Notes

This repository is best described as production-style or production-inspired, not as a fully enterprise-hardened system.

It includes many elements that real production backends use:
	•	reverse proxy
	•	application server
	•	async worker
	•	relational database
	•	cache
	•	health checks
	•	auth
	•	throttling
	•	API docs
	•	Dockerized orchestration

At the same time, truly production-grade systems usually add more around:
	•	CI/CD pipelines
	•	metrics and tracing
	•	centralized logging
	•	secrets managers
	•	autoscaling
	•	infrastructure as code
	•	stronger observability and alerting

This project is intentionally focused on demonstrating backend architecture and practical engineering patterns clearly.

⸻

Current Scope and Intent

This project is meant to answer the question:

Can the developer design and build a serious backend beyond a simple CRUD tutorial?

The answer this repository is designed to show is yes.

It demonstrates:
	•	architecture awareness
	•	familiarity with modern backend tooling
	•	good separation of responsibilities
	•	understanding of deployment stack components
	•	clean API design patterns
	•	awareness of operational concerns

⸻

Future Improvements

Potential next steps for expanding this project:
	•	CI/CD pipeline with GitHub Actions
	•	role-based access control
	•	more advanced order workflows
	•	email notifications
	•	audit logging
	•	Prometheus/Grafana metrics
	•	Sentry or another monitoring platform
	•	stronger production secrets handling
	•	deployment automation for AWS

⸻

Why This Project Matters

Many backend sample projects stop at:
	•	one app
	•	basic CRUD
	•	SQLite
	•	no Docker
	•	no async processing
	•	no caching
	•	no deployment stack

This repository goes further by combining:
	•	application architecture
	•	infrastructure awareness
	•	background jobs
	•	performance features
	•	deployment-style runtime behavior

That makes it more representative of real backend engineering work.

⸻

Author

Built as a backend engineering portfolio project to demonstrate practical, production-style backend development with Django and DRF.

