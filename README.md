# CloudOps Monitoring Platform

A containerized three-tier application built as a hands-on DevOps portfolio project.

The platform uses an Nginx frontend, a FastAPI backend, and a PostgreSQL database. The complete application can be started locally using Docker Compose.

## Architecture

```text
User / Browser
      |
      v
+-------------+
|    Nginx    |
|  Frontend   |
|  Port 3000  |
+-------------+
      |
      v
+-------------+
|   FastAPI   |
|   Backend   |
|  Port 8000  |
+-------------+
      |
      v
+-------------+
| PostgreSQL  |
|  Database   |
|  Port 5432  |
+-------------+
```

## Cloud Deployment

For the cloud setup, I used Terraform to define the AWS infrastructure.

```text
GitHub
   |
   v
GitHub Actions
   |
   v
Amazon ECR
   |
   v
Amazon EKS
   |
   +---- Frontend
   |
   +---- Backend
           |
           v
      Amazon RDS
      PostgreSQL




## Technologies

- Docker
- Docker Compose
- Nginx
- Python
- FastAPI
- PostgreSQL
- Git
- GitHub

## Project Structure

```text
cloudops-monitoring-platform/
├── backend/
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── database/
│   └── init.sql
├── frontend/
│   ├── Dockerfile
│   ├── app.js
│   ├── index.html
│   └── nginx.conf
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

## Running the Application

Create your environment file:

```bash
cp .env.example .env
```

Start the complete stack:

```bash
docker compose up --build
```

Open the frontend:

```text
http://localhost:3000
```

Backend health endpoint:

```text
http://localhost:8000/health
```

Services API:

```text
http://localhost:8000/services
```

## Docker Services

The Docker Compose environment runs three services:

- `frontend` — Nginx web server
- `backend` — FastAPI REST API
- `database` — PostgreSQL database

The backend communicates with PostgreSQL using Docker's internal network and the `database` service name.

## Features

- Containerized frontend and backend
- PostgreSQL persistent storage
- Docker Compose orchestration
- Database health checks
- REST API for service information
- Add and retrieve monitored services
- Environment-variable based database configuration

## DevOps Roadmap

Future improvements include:

- GitHub Actions CI/CD
- Kubernetes deployment
- Container image registry
- Prometheus monitoring
- Grafana dashboards
- Terraform infrastructure
- AWS deployment

## Author

Joel Houapeu
