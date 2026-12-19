# Enterprise Smart Library Management Platform

## Project Overview

A web-based library management system developed
using Python Flask and DevOps technologies.

## Features

- User registration
- Book management
- Book searching
- Book borrowing and returning
- Student and faculty borrowing limits
- System health monitoring
- Web dashboard

## Technologies Used

- Python
- Flask
- HTML, CSS and JavaScript
- In-memory database
- Git and GitHub
- Pytest
- Jenkins
- Docker
- Kubernetes and Minikube
- AWS EC2

## Installation

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

## Run Application

python run.py

Application URL: http://localhost:5000/

## REST API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/health | System health |
| GET | /api/books | List and search books |
| POST | /api/books | Add book |
| POST | /api/users | Register user |
| GET | /api/users/<user_id> | Find user |
| POST | /api/borrow | Borrow book |
| POST | /api/return | Return book |

## Automated Testing

pytest tests/ -v --cov=app

## Docker Deployment

docker build -t library-management-platform:v1.0.0 .

docker run -d -p 127.0.0.1:5001:5000 library-management-platform:v1.0.0

## Kubernetes Deployment

minikube image load library-management-platform:v1.0.0

kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml

kubectl get pods
kubectl get services

## CI/CD Pipeline

Jenkins performs source code checkout,
dependency installation, automated testing,
Docker image building, Kubernetes deployment
and application health verification.

## Kubernetes Features

- Three application replicas
- Load balancing
- Automatic self-healing
- Readiness and liveness probes
- NodePort service on port 30080

## Limitations

The application uses an in-memory database.
Data is not permanently stored or shared between pods.

## Developed By

Sanket Maruti Barhate
