# Quick Start Script - Execute Immediate Tasks
# Run this PowerShell script to complete the first set of tasks today

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Heart Attack System - Quick Start Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Navigate to project directory
$projectPath = "c:\Users\LENOVO\Desktop\Heart Attack - Code\Heart Attack - Code"
Set-Location $projectPath

Write-Host "[1/8] Checking Python environment..." -ForegroundColor Yellow
python --version

Write-Host "`n[2/8] Running unit tests..." -ForegroundColor Yellow
pytest tests/ -v --junitxml=reports/junit.xml

Write-Host "`n[3/8] Checking Docker..." -ForegroundColor Yellow
docker --version

Write-Host "`n[4/8] Building Docker image..." -ForegroundColor Yellow
docker build -t heartattack:test .

Write-Host "`n[5/8] Verifying Git repository..." -ForegroundColor Yellow
git status

Write-Host "`n[6/8] Creating feature branch for T36..." -ForegroundColor Yellow
git checkout master
git pull origin master
git checkout -b feature/T36-project-structure

Write-Host "`n[7/8] Staging all files..." -ForegroundColor Yellow
git add .

Write-Host "`n[8/8] Creating commit..." -ForegroundColor Yellow
git commit -m "T36: Initialize project structure with CI/CD configuration

- Add requirements.txt with Flask and pytest dependencies
- Add Dockerfile for containerized deployment
- Add azure-pipelines.yml with 3-stage CI/CD (Build, Staging, Production)
- Add comprehensive unit tests (16 test cases covering auth, patients, ECA rules)
- Add .gitignore for Python projects
- Add README.md with quick start guide
- Add Wiki templates and documentation
- Add Sprint test report template
- Add PR template for Azure DevOps

Linked Work Item: #36"

Write-Host "`n========================================" -ForegroundColor Green
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Cyan
Write-Host "1. Push branch: git push -u origin feature/T36-project-structure" -ForegroundColor White
Write-Host "2. Open Pull Request in Azure DevOps" -ForegroundColor White
Write-Host "3. Link to Task #36 in Azure Boards" -ForegroundColor White
Write-Host "4. Assign reviewer: ADEL bendisari or team member" -ForegroundColor White
Write-Host "5. Wait for CI pipeline to run (should pass all tests)" -ForegroundColor White
Write-Host "6. Merge after approval (DO NOT delete branch)" -ForegroundColor White
Write-Host ""
Write-Host "Test Results Summary:" -ForegroundColor Cyan
Write-Host "- Test report: reports/junit.xml" -ForegroundColor White
Write-Host "- View tests: pytest tests/ -v" -ForegroundColor White
Write-Host "- Coverage: pytest tests/ --cov=. --cov-report=html" -ForegroundColor White
Write-Host ""
Write-Host "Azure Resources Setup:" -ForegroundColor Cyan
Write-Host "- See IMPLEMENTATION-ROADMAP.md for Azure CLI commands" -ForegroundColor White
Write-Host "- Create: Resource Group, ACR, App Service Plan, Web Apps" -ForegroundColor White
Write-Host ""
Write-Host "Documentation:" -ForegroundColor Cyan
Write-Host "- Full plan: IMPLEMENTATION-ROADMAP.md" -ForegroundColor White
Write-Host "- Wiki template: WIKI-HOME.md" -ForegroundColor White
Write-Host "- Test report template: SPRINT-TEST-REPORT-TEMPLATE.md" -ForegroundColor White
Write-Host "- README: README.md" -ForegroundColor White
