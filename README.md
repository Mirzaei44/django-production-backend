# Pro Backend API

A production-ready backend system built with Django and Django REST Framework, designed with scalability, performance, and real-world architecture in mind.

---

## Overview

This project is a fully containerized backend service that demonstrates how to build a modern API using industry best practices.

It includes authentication, product and order management, asynchronous task processing, caching, rate limiting, and a production-style deployment stack using Docker, Gunicorn, and Nginx.

---

## Tech Stack

- Backend: Django, Django REST Framework  
- Database: PostgreSQL  
- Cache & Message Broker: Redis  
- Async Tasks: Celery  
- Web Server: Gunicorn  
- Reverse Proxy: Nginx  
- Containerization: Docker, Docker Compose  
- API Documentation: DRF Spectacular (OpenAPI / Swagger)  
- Testing: Pytest  

---

## Features

### Authentication
- JWT-based authentication
- User registration and login
- Token refresh support

### Products API
- Full CRUD operations
- Pagination
- Filtering, search, and ordering
- Clean serializer-based validation

### Orders API
- Create and list orders
- Automatic total price calculation
- Linked to authenticated users and products

### Asynchronous Processing
- Background jobs using Celery
- Redis as broker and result backend
- Task examples for product and order events

### Performance & Optimization
- Redis caching
- API rate limiting (throttling)
- Efficient query handling

### Observability
- Health check endpoint
- Structured logging-ready setup

---

## Architecture

Client → Nginx → Gunicorn → Django  
                         ↓  
                    PostgreSQL  

Celery Worker → Redis → Background Tasks  

---

## Project Structure

pro_backend_project/

config/        # Django settings and core configuration
users/         # Authentication and user logic
products/      # Product domain
orders/        # Order domain
health/        # Health check

docker-compose.yml
Dockerfile
nginx/nginx.conf
requirements.txt
pytest.ini

---

## Running the Project

### Build and start services

```bash
docker compose up --build


⸻

Apply migrations

docker compose exec web python manage.py migrate


⸻

Seed sample data

docker compose exec web python manage.py seed_products --count 30


⸻

API Endpoints

Authentication

POST /api/v1/auth/register/
POST /api/v1/auth/login/
POST /api/v1/auth/refresh/

Products

GET    /api/v1/products/
POST   /api/v1/products/
GET    /api/v1/products/{id}/
PATCH  /api/v1/products/{id}/
DELETE /api/v1/products/{id}/

Orders

GET  /api/v1/orders/
POST /api/v1/orders/


⸻

API Documentation

Interactive documentation is available at:

http://127.0.0.1:8080/api/docs/


⸻

Health Check

GET /health/

Example response:

{
  "status": "ok",
  "database": "connected"
}


⸻

Static Files
	•	Collected using Django collectstatic
	•	Served through Nginx
	•	Shared via Docker volumes

⸻

Testing

pytest


⸻

Security
	•	JWT authentication
	•	Rate limiting (DRF throttling)
	•	Environment-based configuration
	•	Access control per user

⸻

Key Highlights
	•	Clean and modular architecture
	•	Fully Dockerized environment
	•	Production-style deployment (Nginx + Gunicorn)
	•	Async task processing with Celery
	•	Scalable and maintainable design

⸻

Future Improvements
	•	CI/CD pipeline (GitHub Actions)
	•	Advanced logging and monitoring
	•	Role-based permissions
	•	API versioning strategy

⸻

Author

This project was built as a production-ready backend system to demonstrate real-world backend engineering practices.

⸻


