# Test Case Creation Guide - Copy & Paste Templates

## TC-T36: Project Structure Validation

**Title**: TC-T36 - Verify Project Structure is Complete

**Precondition**: 
- Repository cloned locally
- Python 3.12+ installed
- Docker installed

**Steps**:

| # | Action | Expected Result |
|---|--------|----------------|
| 1 | Navigate to project root and list files | requirements.txt, Dockerfile, azure-pipelines.yml, tests/ folder, .gitignore, README.md exist |
| 2 | Run `python -m pip install -r requirements.txt` | All dependencies install without errors |
| 3 | Run `pytest tests/ -v` | All tests discovered, at least 15 test cases run |
| 4 | Run `docker build -t heartattack:test .` | Docker image builds successfully, no errors |
| 5 | Validate azure-pipelines.yml | YAML is valid, contains 3 stages (Build, DeployStaging, DeployProduction) |

**Parameters**: None

**Expected Result**: All project files present and functional

---

## TC-T37: Login & Logout API Testing

**Title**: TC-T37 - Authentication API Endpoints

**Precondition**:
- Application running on http://localhost:5000
- Admin user exists in database

**Steps**:

| # | Action | Expected Result |
|---|--------|----------------|
| 1 | POST /login_api with body: `{"email": "@Email", "password": "@Password"}` | Response: @ExpectedStatus, role=@ExpectedRole (if successful) |
| 2 | GET /current_user | Response: 200 OK, user details returned with email and role |
| 3 | GET /logout | Response: 302 redirect to login page, session cleared |
| 4 | GET /current_user (after logout) | Response: 401 Unauthorized or redirect to login |
| 5 | Take screenshot of each response | Evidence attached |

**Parameters**:

| Email | Password | ExpectedStatus | ExpectedRole |
|-------|----------|----------------|--------------|
| admin@cardiocare.com | admin123 | 200 | admin |
| admin@cardiocare.com | wrongpassword | 401 | - |
| nonexistent@test.com | test123 | 401 | - |

**Expected Result**: Authentication works correctly, invalid credentials rejected

---

## TC-T43: Patient CRUD Operations

**Title**: TC-T43 - Create, Read, Update, Delete Patient Records

**Precondition**:
- User authenticated as admin or doctor
- Application running

**Steps**:

| # | Action | Expected Result |
|---|--------|----------------|
| 1 | POST /api/patients with body: `{"nom": "TestNom", "prenom": "TestPrenom", "age": 45, "sexe": "M", "diabete": false, "problemes_pulmonaires": false}` | Response: 201 Created, patient ID returned |
| 2 | GET /api/patients | Response: 200 OK, list includes newly created patient |
| 3 | GET /api/patients/{id} | Response: 200 OK, patient details match creation data |
| 4 | PUT /api/patients/{id} with body: `{"age": 46, "diabete": true}` | Response: 200 OK, message: "Patient mis à jour" |
| 5 | GET /api/patients/{id} (verify update) | Response: 200 OK, age=46, diabete=true |
| 6 | DELETE /api/patients/{id} | Response: 200 or 204, patient deleted |
| 7 | GET /api/patients/{id} (verify deletion) | Response: 404 Not Found |

**Parameters**:

| Nom | Prenom | Age | Sexe | Diabete |
|-----|--------|-----|------|---------|
| Doe | John | 45 | M | false |
| Smith | Jane | 52 | F | true |
| Test | Patient | 30 | M | false |

**Expected Result**: All CRUD operations work correctly

---

## TC-T45: Patient Data Validation

**Title**: TC-T45 - Validate Patient Input Data

**Precondition**:
- User authenticated
- Application running

**Steps**:

| # | Action | Expected Result |
|---|--------|----------------|
| 1 | POST /api/patients with nom="" (empty) | Response: 400 Bad Request, error: "Nom must be at least 2 characters" |
| 2 | POST /api/patients with age=-5 (negative) | Response: 400 Bad Request, error: "Age must be between 0 and 150" |
| 3 | POST /api/patients with age=200 (too high) | Response: 400 Bad Request, error: "Age must be between 0 and 150" |
| 4 | POST /api/patients with sexe="X" (invalid) | Response: 400 Bad Request, error: "Sexe must be M, F, or Autre" |
| 5 | POST /api/patients with valid data | Response: 201 Created, patient created successfully |

**Parameters**:

| Scenario | Nom | Age | Sexe | ExpectedStatus |
|----------|-----|-----|------|----------------|
| Empty name | "" | 45 | M | 400 |
| Negative age | "Doe" | -5 | M | 400 |
| Invalid gender | "Doe" | 45 | "X" | 400 |
| Valid data | "Doe" | 45 | M | 201 |

**Expected Result**: Invalid data rejected with clear error messages

---

## TC-T52: Symptom Registration

**Title**: TC-T52 - Record Patient Symptoms

**Precondition**:
- Patient record exists (patient_id=@PatientID)
- User authenticated as doctor

**Steps**:

| # | Action | Expected Result |
|---|--------|----------------|
| 1 | POST /api/symptoms with body: `{"patient_id": @PatientID, "chest_pain": @ChestPain, "breath_problems": @BreathProblems, "cold_sweat": @ColdSweat}` | Response: 201 Created, symptom ID returned |
| 2 | GET /api/patients/@PatientID | Response includes symptoms data |
| 3 | Verify chest_pain value | Value matches input: @ChestPain |
| 4 | Verify breath_problems value | Value matches input: @BreathProblems |
| 5 | Verify cold_sweat value | Value matches input: @ColdSweat |

**Parameters**:

| PatientID | ChestPain | BreathProblems | ColdSweat | Severity |
|-----------|-----------|----------------|-----------|----------|
| 1 | 0 | 0 | false | None |
| 1 | 1 | 1 | false | Mild |
| 1 | 2 | 1 | true | Moderate |
| 1 | 2 | 2 | true | Severe |

**Expected Result**: Symptoms recorded correctly for patient

---

## TC-T55: Medical Exam Entry

**Title**: TC-T55 - Submit Radiography and Lab Results

**Precondition**:
- Patient record exists (patient_id=@PatientID)
- User authenticated as doctor

**Steps**:

| # | Action | Expected Result |
|---|--------|----------------|
| 1 | POST /api/exams with body: `{"patient_id": @PatientID, "ecg": @ECG, "mri": @MRI, "pulse_rate": @PulseRate, "tcho": @TCHO, "fbs": @FBS}` | Response: 201 Created, exam ID returned |
| 2 | GET /api/exams/@PatientID | Response: 200 OK, exam data returned |
| 3 | Verify ECG result | Value: @ECG (0=normal, 1=abnormal) |
| 4 | Verify MRI result | Value: @MRI (0=normal, 1=abnormal) |
| 5 | Verify cholesterol level | Value: @TCHO (within valid range) |

**Parameters**:

| PatientID | ECG | MRI | PulseRate | TCHO | FBS | RiskLevel |
|-----------|-----|-----|-----------|------|-----|-----------|
| 1 | 0 | 0 | 70 | 15 | 90 | Low |
| 1 | 1 | 0 | 85 | 22 | 110 | Medium |
| 1 | 1 | 1 | 95 | 28 | 130 | High |

**Expected Result**: Exam results saved correctly

---

## TC-US27: Automated Diagnosis

**Title**: TC-US27 - Heart Attack Risk Assessment

**Precondition**:
- Patient exists with symptoms and exam data
- Diagnosis algorithm configured

**Steps**:

| # | Action | Expected Result |
|---|--------|----------------|
| 1 | Ensure patient has diabetes=true, chest_pain=2, breath_problems=1 | Data configured |
| 2 | Ensure patient has MRI=1, ECG=1, TCHO>20 | Exam data configured |
| 3 | POST /api/diagnose/@PatientID | Response: 200 OK, diagnosis result returned |
| 4 | Verify attack_status | Value: "ST" (STEMI detected) |
| 5 | Verify hospitalisation | Value: true (requires hospitalization) |
| 6 | Verify decision | Value: "OP1" (immediate operation) |

**Parameters**:

| Diabetes | ChestPain | BreathProb | MRI | ECG | TCHO | ExpectedDiagnosis |
|----------|-----------|------------|-----|-----|------|-------------------|
| true | 2 | 1 | 1 | 1 | 25 | ST (STEMI) |
| false | 1 | 0 | 0 | 1 | 15 | NSTEMI |
| true | 2 | 1 | 1 | 1 | 15 | NSTEMI (low cholesterol) |

**Expected Result**: Diagnosis algorithm produces correct risk assessment

---

## TC-US30: Environment Validation

**Title**: TC-US30 - Staging and Production Environment Validation

**Precondition**:
- Azure resources created (Resource Group, ACR, Web Apps)
- CI/CD pipeline configured

**Steps**:

| # | Action | Expected Result |
|---|--------|----------------|
| 1 | Navigate to https://app-heartattack-staging-g5.azurewebsites.net | Page loads, shows login screen |
| 2 | Check Azure Portal - App Service logs | No errors, app running |
| 3 | Deploy test build to staging via pipeline | Pipeline completes successfully |
| 4 | Run smoke test: curl https://app-heartattack-staging-g5.azurewebsites.net | Response: 200 OK or 302 redirect |
| 5 | Navigate to https://app-heartattack-prod-g5.azurewebsites.net | Page loads, shows login screen |
| 6 | Test manual approval gate | Approval required before production deployment |

**Parameters**: None

**Expected Result**: Both environments accessible and functional

---

## How to Use These Test Cases

### In Azure Test Plans:

1. **Create Test Plan**: "Sprint 1 - Heart Attack System"

2. **Create Test Suites**:
   - Authentication Tests (TC-T36, TC-T37)
   - Patient Management Tests (TC-T43, TC-T45)
   - Symptom & Exam Tests (TC-T52, TC-T55)
   - Diagnosis Tests (TC-US27)
   - Environment Tests (TC-US30)

3. **For each test case**:
   - Copy the Steps table into Azure Test Plans steps
   - Copy the Parameters table into Parameters tab
   - Link to corresponding Task/User Story
   - Assign to tester

4. **Execute with Test Runner**:
   - Open test case → "Run for web application"
   - Perform each step
   - Capture screenshots (Win+Shift+S)
   - Attach to steps
   - Mark Pass/Fail
   - Create bugs from failed steps

5. **Attach Evidence**:
   - Screenshots (PNG files)
   - API responses (JSON files)
   - Browser console logs (TXT files)
   - Pipeline logs (if applicable)
   - reports/junit.xml from unit tests

---

**Total Test Cases**: 8 comprehensive test scenarios covering all core functionality
