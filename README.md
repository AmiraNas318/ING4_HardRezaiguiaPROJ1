# Heart Attack Diagnostic System

[![Build Status](https://dev.azure.com/[YOUR_ORG]/[YOUR_PROJECT]/_apis/build/status/heartattack-pipeline)](https://dev.azure.com/[YOUR_ORG]/[YOUR_PROJECT]/_build)
[![Test Coverage](https://img.shields.io/badge/coverage-78%25-green)](https://dev.azure.com/[YOUR_ORG]/[YOUR_PROJECT]/_build)

Cardiac care management system for heart attack diagnosis using ECA (Event-Condition-Action) rules. Built with Flask and deployed on Azure.

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- Docker (optional)
- Git

### Local Development

```bash
# Clone repository
git clone <YOUR_AZURE_DEVOPS_REPO_URL>
cd "Heart Attack - Code"

# Install dependencies
pip install -r requirements.txt

# Run application
python app.py
```

Application runs at: http://127.0.0.1:5000

**Default Login**: admin@cardiocare.com / admin123

### Run Tests

```bash
# Install test dependencies (already in requirements.txt)
pip install pytest pytest-cov

# Run all tests
pytest tests/ -v

# With coverage report
pytest tests/ -v --cov=. --cov-report=html

# Generate JUnit XML for CI
pytest tests/ -v --junitxml=reports/junit.xml
```

### Docker

```bash
# Build image
docker build -t heartattack:latest .

# Run container
docker run -p 5000:5000 heartattack:latest
```

## 📋 Features

- **User Management**: Admin, doctor, and patient role-based access
- **Patient Records**: Comprehensive patient data with medical history
- **Symptom Tracking**: Record chest pain, breathing problems, vital signs
- **Diagnostic Imaging**: ECG, MRI, cholesterol levels, echography
- **ECA Diagnosis Engine**: Automated heart attack risk assessment
- **Secure Authentication**: Password hashing, session management

## 🏗️ Architecture

```
Heart Attack System
├── Flask Backend (Python 3.12)
├── SQLite Database (Dev) / Azure SQL (Prod)
├── REST API (20 endpoints)
├── HTML/CSS/JS Frontend
└── Docker Container Deployment
```

## 🧪 Testing

### Unit Tests (pytest)
- Authentication tests (`test_auth.py`)
- Patient management tests (`test_patients.py`)
- ECA rules tests (`test_eca_rules.py`)
- Smoke tests (`test_smoke.py`)

### Manual Tests (Azure Test Plans)
- User authentication flows
- Patient CRUD operations
- Diagnostic algorithm validation
- API integration tests

## 🔄 CI/CD Pipeline

Azure DevOps Pipeline with 3 stages:

1. **Build & Test**: Install deps → Run pytest → Build Docker image → Push to ACR
2. **Deploy Staging**: Deploy to staging → Smoke tests
3. **Deploy Production**: Manual approval → Deploy to prod → Final validation

## 🌐 Environments

| Environment | URL | Purpose |
|-------------|-----|---------|
| **Development** | http://localhost:5000 | Local development |
| **Staging** | https://app-heartattack-staging.azurewebsites.net | PR validation |
| **Production** | https://app-heartattack-prod.azurewebsites.net | Live system |

## 📚 Documentation

- [Wiki Home](./WIKI-HOME.md) - Complete project documentation
- [Sprint Test Report Template](./SPRINT-TEST-REPORT-TEMPLATE.md)
- [Pull Request Template](./.azure/pr-template.md)
- [API Endpoints](#) - See Wiki for full API documentation

## 🔧 Technology Stack

- **Backend**: Flask 3.0, Flask-SQLAlchemy 3.1
- **Database**: SQLite (dev), Azure SQL (prod)
- **Testing**: pytest, pytest-cov, Azure Test Plans
- **CI/CD**: Azure DevOps Pipelines
- **Deployment**: Docker, Azure Web App for Containers
- **Monitoring**: Azure Application Insights (future)

## 🤝 Contributing

### Git Workflow

1. Create feature branch: `git checkout -b feature/T<ID>-description`
2. Implement changes with tests
3. Commit: `git commit -m "T<ID>: Description"`
4. Push: `git push -u origin feature/T<ID>-description`
5. Open Pull Request in Azure Repos
6. Assign reviewer, link Work Item, attach test evidence
7. Merge after approval (DO NOT delete branch)

### Branch Naming
- Feature: `feature/T<ID>-short-desc`
- Bugfix: `bugfix/B<ID>-short-desc`

## 📦 Project Structure

```
Heart Attack - Code/
├── app.py                  # Main Flask application
├── models.py               # Database models (alternate)
├── eca_rules.py           # Diagnostic algorithm
├── requirements.txt        # Python dependencies
├── Dockerfile             # Container configuration
├── azure-pipelines.yml    # CI/CD pipeline
├── .gitignore             # Git ignore rules
├── instance/              # SQLite database (generated)
├── static/
│   └── styles.css         # Application styles
├── templates/
│   ├── index.html         # Main dashboard
│   └── login.html         # Login page
└── tests/
    ├── conftest.py        # Pytest fixtures
    ├── test_smoke.py      # Smoke tests
    ├── test_auth.py       # Authentication tests
    ├── test_patients.py   # Patient CRUD tests
    └── test_eca_rules.py  # Diagnostic logic tests
```

## 🐛 Troubleshooting

### Common Issues

**Tests fail locally**
```bash
# Ensure dependencies are installed
pip install -r requirements.txt

# Check Python version
python --version  # Should be 3.12+
```

**Docker build fails**
```bash
# Clean build cache
docker system prune -a

# Rebuild without cache
docker build --no-cache -t heartattack:latest .
```

**Database errors**
```bash
# Delete existing database
rm -rf instance/

# Restart application (will recreate DB)
python app.py
```

## 📝 License

Educational project for DevOps coursework.

## 👥 Team

- **Product Owner**: [Name]
- **Developers**: [Names]
- **Testers**: [Your Name]
- **Professor**: [Professor Name]

## 📞 Support

- Azure DevOps: [Project URL]
- Wiki: [Wiki URL]
- Issues: Use Azure Boards

---

*Last Updated*: November 22, 2025
