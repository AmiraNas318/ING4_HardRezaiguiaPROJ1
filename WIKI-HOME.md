# Heart Attack Diagnostic System - Project Wiki

## Project Overview
Cardiac care management system for heart attack diagnosis using ECA (Event-Condition-Action) rules. Supports patient management, symptom tracking, diagnostic imaging analysis, and automated diagnosis recommendations.

## Technology Stack
- **Backend**: Python 3.12, Flask 3.0
- **Database**: SQLite (development), Azure SQL (production)
- **Frontend**: HTML5, CSS3, JavaScript
- **Deployment**: Docker, Azure Web App for Containers
- **CI/CD**: Azure DevOps Pipelines
- **Testing**: pytest, Azure Test Plans

## Quick Links
- [Azure DevOps Project](https://dev.azure.com/[YOUR_ORG]/[YOUR_PROJECT])
- [Staging Environment](https://app-heartattack-staging.azurewebsites.net)
- [Production Environment](https://app-heartattack-prod.azurewebsites.net)
- [Container Registry](https://portal.azure.com/#view/Microsoft_Azure_ContainerRegistries)

## Local Development Setup

### Prerequisites
- Python 3.12+
- Git
- Docker (optional)

### Installation
```bash
# Clone repository
git clone <REPO_URL>
cd "Heart Attack - Code"

# Install dependencies
pip install -r requirements.txt

# Run application
python app.py
```

Application runs at: http://127.0.0.1:5000

### Default Credentials
- Admin: admin@cardiocare.com / admin123

## Git Workflow

### Branch Naming
- Feature: `feature/T<ID>-description` (e.g., `feature/T101-user-auth`)
- Bugfix: `bugfix/B<ID>-description` (e.g., `bugfix/B001-login-fix`)

### Branch Commands
```bash
# Create feature branch
git checkout master
git pull origin master
git checkout -b feature/T101-description

# Commit and push
git add .
git commit -m "T101: Implement feature description"
git push -u origin feature/T101-description
```

### Pull Request Process
1. Open PR in Azure Repos
2. Link to Work Item (Task/User Story)
3. Assign at least 1 reviewer
4. Attach test evidence (Test Run ID, screenshots)
5. Wait for CI pipeline to pass
6. Address review comments
7. Merge after approval
8. **DO NOT delete branch** (professor requirement)

## Testing Strategy

### Unit Tests
```bash
# Run all tests
pytest tests/ -v

# With coverage
pytest tests/ -v --cov=. --cov-report=html

# Generate JUnit XML for CI
pytest tests/ -v --junitxml=reports/junit.xml
```

### Manual Test Cases (Azure Test Plans)
- Create Test Plan per sprint
- Link Test Cases to User Stories/Tasks
- Use Parameters for test data
- Capture screenshots during execution
- Create Bugs from failed steps

## CI/CD Pipeline

### Pipeline Stages
1. **Build & Test**: Install deps, run pytest, build Docker image
2. **Deploy Staging**: Deploy to staging environment, smoke tests
3. **Manual Approval**: Requires approval before production
4. **Deploy Production**: Deploy to production, final smoke tests

### Pipeline Triggers
- Push to `master`: Full pipeline (Build → Staging → Approval → Production)
- Push to `feature/*`: Build & Test only

## Environment Configuration

### Staging
- URL: https://app-heartattack-staging.azurewebsites.net
- Purpose: PR validation, manual testing
- Database: Isolated staging DB

### Production
- URL: https://app-heartattack-prod.azurewebsites.net
- Purpose: Live system
- Database: Production DB with backups

## API Endpoints

### Authentication
- `POST /login_api`: User login
- `GET /logout`: User logout
- `GET /current_user`: Get current session user

### Patient Management
- `GET /api/patients`: List all patients
- `POST /api/patients`: Create patient
- `GET /api/patients/<id>`: Get patient details
- `DELETE /api/patients/<id>`: Delete patient

### Diagnostics
- `POST /api/symptoms`: Record symptoms
- `POST /api/exams`: Submit diagnostic exams
- `POST /api/diagnose/<patient_id>`: Run diagnosis algorithm

## Troubleshooting

### Common Issues

**Pipeline fails on test stage**
- Check `reports/junit.xml` in pipeline artifacts
- Verify all dependencies in `requirements.txt`
- Review test logs in Azure Pipelines

**Deployment fails to Azure**
- Verify service connection is active
- Check App Service logs: `az webapp log tail --name <APP_NAME> --resource-group <RG>`
- Ensure Dockerfile builds locally: `docker build -t test .`

**Database migration issues**
- Check migration logic in `app.py` (lines 80-95)
- Verify SQLite database permissions in instance/ folder
- For Azure SQL, check connection string in App Settings

## Sprint Reports
- [Sprint 1 Test Report](./Sprint-1-Test-Report.md)
- [Sprint 2 Test Report](./Sprint-2-Test-Report.md)

## Team Contacts
- **Product Owner**: [Name]
- **Scrum Master**: [Name]
- **Developers**: [Names]
- **Testers**: [Your Name]

---
*Last Updated*: 2025-01-22
