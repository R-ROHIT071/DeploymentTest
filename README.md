# DeploymentTest

A sample Python Flask application for testing DeployGuard CI/CD risk assessment.

## Features

- REST API with health check and data endpoints
- Comprehensive test suite with pytest
- Docker containerization
- GitHub Actions CI/CD pipeline with DeployGuard integration

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python src/app.py
```

3. Run tests:
```bash
python -m pytest tests/
```

## API Endpoints

- `GET /` - Home endpoint
- `GET /health` - Health check
- `GET /api/data` - Sample data
- `POST /api/process` - Process JSON data

## CI/CD Pipeline

The GitHub Actions workflow includes:
- Automated testing
- Security scanning
- DeployGuard risk assessment
- Conditional deployment based on risk score

## DeployGuard Integration

The pipeline integrates with DeployGuard for AI-powered risk assessment:
- Analyzes pipeline metadata
- Predicts deployment success probability
- Blocks high-risk deployments
- Provides risk mitigation recommendations