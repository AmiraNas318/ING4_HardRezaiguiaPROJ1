# DevOps Implementation Roadmap - Heart Attack System

**Project**: ING4_PRG1_PO_REZAIGUIA_G5  
**Team Members**: ADEL bendisari, Amine Dubs, guerroudji.beka31@gmail.com, soltane rezaiguia  
**Date**: November 22, 2025

---

## 📋 USER STORIES OVERVIEW

| ID | User Story | Owner | Priority | Status |
|----|------------|-------|----------|--------|
| 23 | US-M1 – User Authentication | ADEL bendisari | Must Have | New |
| 24 | US-M2 – Patient Management (CRUD) | Amine Dubs | Must Have | New |
| 25 | US-M3 – Symptoms Registration | guerroudji.beka31@gmail.com | Must Have | New |
| 26 | US-M4 – Radiography & Medical Exams | ADEL bendisari | Must Have | New |
| 27 | US-M5 – Automated Heart Attack Diagnosis | guerroudji.beka31@gmail.com | Must Have | New |
| 28 | US-M6 – Patient Portal | Amine Dubs | Must Have | New |
| 29 | US-M7 – Manual Test Cases & Bug Tracking | Amine Dubs | Must Have | New |
| 30 | US-M8 – Environment Management | ADEL bendisari | Must Have | New |
| 31 | US-C1 – Admin Dashboard & Statistics | guerroudji.beka31@gmail.com | Could Have | New |
| 32 | US-C2 – Doctor Management (CRUD) | ADEL bendisari | Could Have | New |
| 33 | US-C3 – Export Medical Report | guerroudji.beka31@gmail.com | Could Have | New |
| 34 | US-W1 – Interactive Charts | Amine Dubs | Won't Have | New |
| 35 | US-W2 – Email Notifications | ADEL bendisari | Won't Have | New |

---

## 🎯 SPRINT 1 - FOUNDATION (US-M1, US-M2, US-M8)

### User Story 23: US-M1 – User Authentication

**Branch**: `feature/US23-user-authentication`

#### Task 36: T1.1 – Initialize Project Structure
**Branch**: `feature/T36-project-structure`

```powershell
# Create branch
git checkout master
git pull origin master
git checkout -b feature/T36-project-structure

# Already completed - we have:
# ✅ requirements.txt
# ✅ Dockerfile
# ✅ azure-pipelines.yml
# ✅ tests/ folder
# ✅ .gitignore
# ✅ README.md

# Commit and push
git add .
git commit -m "T36: Initialize project structure with CI/CD configuration"
git push -u origin feature/T36-project-structure

# Open PR: Link to Task 36, assign reviewer, merge to master
```

**Test Case**: TC-T36 - Verify project structure is complete
- Step 1: Check requirements.txt exists with all dependencies
- Step 2: Build Docker image successfully
- Step 3: Run pytest tests/ -v (should discover all tests)
- Step 4: Verify azure-pipelines.yml is valid YAML

---

#### Task 37: T1.2 – Implement Login & Logout APIs
**Branch**: `feature/T37-login-logout-api`

**Status**: ✅ Already implemented in `app.py`
- `/login_api` (POST) - lines 128-140
- `/logout` (GET) - lines 123-126
- `/current_user` (GET) - lines 142-153

```powershell
git checkout master
git pull origin master
git checkout -b feature/T37-login-logout-api

# No code changes needed - already implemented
# Add documentation comments to app.py

git add app.py
git commit -m "T37: Document login and logout API endpoints"
git push -u origin feature/T37-login-logout-api
```

**Test Case**: TC-T37 - Login & Logout API
- **Precondition**: Admin user exists in database
- **Step 1**: POST /login_api with valid credentials
  - Body: `{"email": "admin@cardiocare.com", "password": "admin123"}`
  - Expected: 200 OK, session created, role returned
- **Step 2**: GET /current_user
  - Expected: 200 OK, user info returned
- **Step 3**: GET /logout
  - Expected: 302 redirect, session cleared
- **Step 4**: GET /current_user (after logout)
  - Expected: 401 Unauthorized or redirect to login

**Parameters**:
| Email | Password | ExpectedRole | ShouldSucceed |
|-------|----------|--------------|---------------|
| admin@cardiocare.com | admin123 | admin | true |
| admin@cardiocare.com | wrongpass | - | false |
| nonexistent@test.com | test123 | - | false |

---

#### Task 38: T1.3 – Implement Password Reset
**Branch**: `feature/T38-password-reset`

**Status**: ❌ Not implemented yet

```powershell
git checkout master
git pull origin master
git checkout -b feature/T38-password-reset

# Add to app.py:
```

**Code to add** (after line 140 in app.py):

```python
@app.route('/api/request_password_reset', methods=['POST'])
def request_password_reset():
    """Request password reset - generates reset token."""
    data = request.get_json()
    email = data.get('email')
    
    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify({'error': 'Email not found'}), 404
    
    # Generate reset token (simplified - in production use proper token generation)
    import secrets
    reset_token = secrets.token_urlsafe(32)
    
    # Store token in session or database (simplified implementation)
    session[f'reset_token_{email}'] = reset_token
    
    # TODO: Send email with reset link (placeholder)
    reset_link = f"http://localhost:5000/reset_password?token={reset_token}&email={email}"
    
    return jsonify({
        'message': 'Password reset link generated',
        'reset_link': reset_link  # In production, send via email
    }), 200


@app.route('/api/reset_password', methods=['POST'])
def reset_password():
    """Reset password with valid token."""
    data = request.get_json()
    email = data.get('email')
    token = data.get('token')
    new_password = data.get('new_password')
    
    # Verify token
    stored_token = session.get(f'reset_token_{email}')
    if not stored_token or stored_token != token:
        return jsonify({'error': 'Invalid or expired token'}), 403
    
    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    # Update password
    user.password = generate_password_hash(new_password)
    db.session.commit()
    
    # Clear token
    session.pop(f'reset_token_{email}', None)
    
    return jsonify({'message': 'Password reset successful'}), 200
```

**Test file**: `tests/test_password_reset.py`

```python
"""Unit tests for password reset functionality."""
import pytest
from app import User, db
from werkzeug.security import generate_password_hash


def test_request_password_reset_valid_email(client, app):
    """Test password reset request with valid email."""
    with app.app_context():
        user = User(
            nom='Test',
            prenom='User',
            email='test@reset.com',
            password=generate_password_hash('oldpass123'),
            role='patient'
        )
        db.session.add(user)
        db.session.commit()
    
    response = client.post('/api/request_password_reset', json={
        'email': 'test@reset.com'
    })
    
    assert response.status_code == 200
    data = response.get_json()
    assert 'reset_link' in data


def test_request_password_reset_invalid_email(client):
    """Test password reset request with non-existent email."""
    response = client.post('/api/request_password_reset', json={
        'email': 'nonexistent@test.com'
    })
    
    assert response.status_code == 404


def test_reset_password_with_valid_token(client, app):
    """Test password reset with valid token."""
    with app.app_context():
        user = User(
            nom='Test',
            prenom='User',
            email='test@reset.com',
            password=generate_password_hash('oldpass123'),
            role='patient'
        )
        db.session.add(user)
        db.session.commit()
    
    # Request reset
    response = client.post('/api/request_password_reset', json={
        'email': 'test@reset.com'
    })
    data = response.get_json()
    
    # Extract token from reset link
    reset_link = data['reset_link']
    token = reset_link.split('token=')[1].split('&')[0]
    
    # Reset password
    response = client.post('/api/reset_password', json={
        'email': 'test@reset.com',
        'token': token,
        'new_password': 'newpass456'
    })
    
    assert response.status_code == 200
    
    # Verify can login with new password
    response = client.post('/login_api', json={
        'email': 'test@reset.com',
        'password': 'newpass456'
    })
    assert response.status_code == 200
```

```powershell
# After implementing
git add app.py tests/test_password_reset.py
git commit -m "T38: Implement password reset functionality"
git push -u origin feature/T38-password-reset
```

**Manual Test Case**: TC-T38 - Password Reset Flow
- Step 1: POST /api/request_password_reset with valid email
- Step 2: Verify reset link is generated
- Step 3: POST /api/reset_password with token and new password
- Step 4: Verify user can login with new password
- Step 5: Verify old password no longer works

---

#### Task 39: T1.4 – Frontend Login Form
**Branch**: `feature/T39-frontend-login`

**Status**: ✅ Already exists - `templates/login.html`

**Enhancement**: Add "Forgot Password" link

```powershell
git checkout master
git pull origin master
git checkout -b feature/T39-frontend-login

# Edit templates/login.html - add forgot password link
```

**Test Case**: TC-T39 - Login Form UI
- Step 1: Navigate to /login
- Step 2: Verify email input field exists
- Step 3: Verify password input field exists
- Step 4: Verify "Login" button exists
- Step 5: Enter credentials and submit
- Step 6: Verify redirect to dashboard on success

---

#### Task 40: T1.5 – Unit Test Authentication
**Branch**: `feature/T40-unit-test-auth`

**Status**: ✅ Already implemented - `tests/test_auth.py`

```powershell
git checkout master
git pull origin master
git checkout -b feature/T40-unit-test-auth

# Run tests to verify
pytest tests/test_auth.py -v

# Should show:
# test_login_with_valid_credentials PASSED
# test_login_with_invalid_credentials PASSED
# test_login_with_nonexistent_user PASSED
# test_logout PASSED

git add tests/test_auth.py
git commit -m "T40: Complete unit tests for authentication"
git push -u origin feature/T40-unit-test-auth
```

---

#### Task 41: T1.6 – Documentation in Wiki
**Branch**: `feature/T41-auth-wiki`

**Content for Wiki**:

```markdown
# User Authentication Documentation

## Overview
Role-based authentication system supporting admin, doctor, and patient roles.

## API Endpoints

### POST /login_api
Authenticate user and create session.

**Request Body**:
```json
{
  "email": "admin@cardiocare.com",
  "password": "admin123"
}
```

**Response** (200 OK):
```json
{
  "message": "Connexion réussie",
  "role": "admin"
}
```

### GET /logout
Destroy user session and redirect to login.

### GET /current_user
Get currently authenticated user information.

**Response** (200 OK):
```json
{
  "id": 1,
  "nom": "Admin",
  "prenom": "Master",
  "email": "admin@cardiocare.com",
  "role": "admin"
}
```

### POST /api/request_password_reset
Request password reset token.

### POST /api/reset_password
Reset password with valid token.

## User Roles

| Role | Permissions |
|------|-------------|
| **admin** | Full system access, user management |
| **doctor** | Patient records, diagnostics, exam entry |
| **patient** | View own records only |

## Default Users

| Email | Password | Role |
|-------|----------|------|
| admin@cardiocare.com | admin123 | admin |

## Security Features
- Password hashing (Werkzeug)
- Session management (Flask sessions)
- CSRF protection (SameSite cookies)
- Role-based access control

## Testing
- Unit tests: `tests/test_auth.py`
- Coverage: 4 test cases
- Run: `pytest tests/test_auth.py -v`
```

```powershell
git add WIKI-HOME.md
git commit -m "T41: Add authentication documentation to wiki"
git push -u origin feature/T41-auth-wiki
```

---

### User Story 24: US-M2 – Patient Management (CRUD)

**Branch**: `feature/US24-patient-management`

#### Task 42: T2.1 – Design Patient Model
**Status**: ✅ Already implemented - `app.py` lines 24-34

#### Task 43: T2.2 – Implement Patient CRUD API
**Status**: ✅ Already implemented:
- GET /api/patients (list) - line 266
- POST /api/patients (create) - line 281
- GET /api/patients/<id> (read) - line 331
- DELETE /api/patients/<id> (delete) - line 359

**Branch**: `feature/T43-patient-crud-api`

```powershell
git checkout master
git pull origin master
git checkout -b feature/T43-patient-crud-api

# Add PUT endpoint for update (missing)
```

**Add to app.py** (after line 357):

```python
@app.route('/api/patients/<int:id>', methods=['PUT'])
def update_patient(id):
    """Update existing patient record."""
    if 'user_id' not in session:
        return jsonify({'error': 'Non authentifié'}), 401
    
    try:
        patient = Patient.query.get(id)
        if not patient:
            return jsonify({'error': 'Patient non trouvé'}), 404
        
        data = request.get_json()
        
        # Update fields
        if 'nom' in data:
            patient.nom = data['nom']
        if 'prenom' in data:
            patient.prenom = data['prenom']
        if 'age' in data:
            patient.age = data['age']
        if 'sexe' in data:
            patient.sexe = data['sexe']
        if 'diabete' in data:
            patient.diabete = data['diabete']
        if 'problemes_pulmonaires' in data:
            patient.problemes_pulmonaires = data['problemes_pulmonaires']
        if 'autres_antecedents' in data:
            patient.autres_antecedents = data['autres_antecedents']
        
        db.session.commit()
        
        return jsonify({
            'message': 'Patient mis à jour',
            'id': patient.id
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
```

#### Task 44: T2.3 – Create Patient Form (UI)
**Status**: ⚠️ Exists in `templates/index.html` but needs enhancement

#### Task 45: T2.4 – Validation & Error Handling
**Branch**: `feature/T45-patient-validation`

**Add validation to app.py** (update POST /api/patients):

```python
# Add after line 281, replace existing implementation
@app.route('/api/patients', methods=['POST'])
def create_patient():
    """Create new patient with validation."""
    if 'user_id' not in session:
        return jsonify({'error': 'Non authentifié'}), 401
    
    try:
        data = request.get_json()
        
        # Validation
        errors = []
        
        if not data.get('nom') or len(data['nom'].strip()) < 2:
            errors.append('Nom must be at least 2 characters')
        
        if not data.get('prenom') or len(data['prenom'].strip()) < 2:
            errors.append('Prenom must be at least 2 characters')
        
        age = data.get('age')
        if not age or not isinstance(age, int) or age < 0 or age > 150:
            errors.append('Age must be between 0 and 150')
        
        if data.get('sexe') not in ['M', 'F', 'Autre']:
            errors.append('Sexe must be M, F, or Autre')
        
        if errors:
            return jsonify({'error': 'Validation failed', 'details': errors}), 400
        
        # Create patient (existing logic)
        patient = Patient(
            user_id=data.get('user_id'),
            nom=data['nom'].strip(),
            prenom=data['prenom'].strip(),
            age=data['age'],
            sexe=data['sexe'],
            diabete=data.get('diabete', False),
            problemes_pulmonaires=data.get('problemes_pulmonaires', False),
            autres_antecedents=data.get('autres_antecedents', ''),
            created_at=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        )
        
        db.session.add(patient)
        db.session.commit()
        
        return jsonify({
            'message': 'Patient créé',
            'id': patient.id
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
```

#### Task 46: T2.5 – Unit Test CRUD
**Status**: ✅ Already implemented - `tests/test_patients.py`

**Add test for UPDATE** in `tests/test_patients.py`:

```python
def test_update_patient(authenticated_session, app):
    """Test updating an existing patient record."""
    # Create patient first
    with app.app_context():
        patient = Patient(
            nom='Original',
            prenom='Name',
            age=40,
            sexe='M',
            diabete=False,
            problemes_pulmonaires=False,
            created_at='2025-01-01'
        )
        db.session.add(patient)
        db.session.commit()
        patient_id = patient.id
    
    # Update patient
    response = authenticated_session.put(f'/api/patients/{patient_id}', json={
        'nom': 'Updated',
        'age': 45,
        'diabete': True
    })
    
    assert response.status_code == 200
    
    # Verify changes
    with app.app_context():
        patient = Patient.query.get(patient_id)
        assert patient.nom == 'Updated'
        assert patient.age == 45
        assert patient.diabete is True
        assert patient.prenom == 'Name'  # Unchanged
```

#### Task 47: T2.6 – Document Patient Entity
**Add to Wiki**:

```markdown
# Patient Management Documentation

## Patient Model

### Fields
| Field | Type | Description | Required |
|-------|------|-------------|----------|
| id | Integer | Primary key | Auto |
| user_id | Integer | Link to User (if patient has account) | No |
| nom | String(50) | Last name | Yes |
| prenom | String(50) | First name | Yes |
| age | Integer | Age in years | Yes |
| sexe | String(10) | Gender (M/F/Autre) | Yes |
| diabete | Boolean | Diabetes history | No |
| problemes_pulmonaires | Boolean | Pulmonary issues history | No |
| autres_antecedents | String(200) | Other medical history | No |
| created_at | String(40) | Creation timestamp | Auto |
| doctor_id | Integer | Assigned doctor | No |

## API Endpoints

### GET /api/patients
List all patients.

**Response** (200 OK):
```json
[
  {
    "id": 1,
    "nom": "Doe",
    "prenom": "John",
    "age": 45,
    "sexe": "M",
    "diabete": false,
    "problemes_pulmonaires": false,
    "autres_antecedents": "None",
    "created_at": "2025-01-15 10:30:00"
  }
]
```

### POST /api/patients
Create new patient.

**Request Body**:
```json
{
  "nom": "Doe",
  "prenom": "John",
  "age": 45,
  "sexe": "M",
  "diabete": false,
  "problemes_pulmonaires": false,
  "autres_antecedents": "Hypertension"
}
```

### PUT /api/patients/<id>
Update existing patient.

### DELETE /api/patients/<id>
Delete patient record.

## Validation Rules
- Nom: Minimum 2 characters
- Prenom: Minimum 2 characters
- Age: 0-150
- Sexe: Must be 'M', 'F', or 'Autre'

## Testing
- Unit tests: `tests/test_patients.py`
- Coverage: 5 test cases (CRUD + validation)
- Run: `pytest tests/test_patients.py -v`
```

---

### User Story 30: US-M8 – Environment Management (Dev & Staging)

#### Task: Setup Azure Resources

**Execute Azure CLI commands** (from Section B.3 in main documentation):

```powershell
# Login to Azure
az login

# Set subscription
az account set --subscription <YOUR_SUBSCRIPTION_ID>

# Create resource group
az group create --name rg-heartattack-dev --location eastus

# Create Container Registry
az acr create --resource-group rg-heartattack-dev --name acrheartatackrezaiguia --sku Basic --admin-enabled true

# Create App Service Plan
az appservice plan create --name plan-heartattack --resource-group rg-heartattack-dev --is-linux --sku B1

# Create Web Apps
az webapp create --resource-group rg-heartattack-dev --plan plan-heartattack --name app-heartattack-staging-g5 --deployment-container-image-name acrheartatackrezaiguia.azurecr.io/heartattack:latest

az webapp create --resource-group rg-heartattack-dev --plan plan-heartattack --name app-heartattack-prod-g5 --deployment-container-image-name acrheartatackrezaiguia.azurecr.io/heartattack:latest

# Configure web apps
az webapp config appsettings set --resource-group rg-heartattack-dev --name app-heartattack-staging-g5 --settings WEBSITES_PORT=5000 FLASK_ENV=staging

az webapp config appsettings set --resource-group rg-heartattack-dev --name app-heartattack-prod-g5 --settings WEBSITES_PORT=5000 FLASK_ENV=production
```

**Manual Test Case**: TC-US30 - Environment Validation
- Step 1: Verify staging URL is accessible
- Step 2: Deploy sample build to staging
- Step 3: Run smoke tests on staging
- Step 4: Verify production URL is accessible
- Step 5: Test manual approval gate works

---

## 🎯 SPRINT 2 - CORE FEATURES (US-M3, US-M4, US-M5)

### User Story 25: US-M3 – Symptoms Registration

#### Task 48: T3.1 – Create Symptoms Model
**Status**: ✅ Already implemented - `app.py` lines 36-41

#### Task 49: T3.2 – Link Symptoms to Patient
**Status**: ✅ Already implemented - Foreign key relationship

#### Task 50: T3.3 – API for Add/Edit Symptoms
**Status**: ✅ POST /api/symptoms implemented (line 377)

**Add PUT endpoint**:

```python
@app.route('/api/symptoms/<int:id>', methods=['PUT'])
def update_symptom(id):
    """Update existing symptom record."""
    if 'user_id' not in session:
        return jsonify({'error': 'Non authentifié'}), 401
    
    try:
        symptom = Symptom.query.get(id)
        if not symptom:
            return jsonify({'error': 'Symptom not found'}), 404
        
        data = request.get_json()
        
        if 'chest_pain' in data:
            symptom.chest_pain = data['chest_pain']
        if 'breath_problems' in data:
            symptom.breath_problems = data['breath_problems']
        if 'cold_sweat' in data:
            symptom.cold_sweat = data['cold_sweat']
        
        db.session.commit()
        
        return jsonify({
            'message': 'Symptom updated',
            'id': symptom.id
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
```

#### Task 51: T3.4 – UI for Symptoms Entry
Create `templates/symptoms.html`

#### Task 52: T3.5 – Manual Test Case (Symptoms)
**Test Case**: TC-T52 - Record Patient Symptoms

**Precondition**: Patient record exists (ID=1)

**Steps**:
1. POST /api/symptoms with patient_id=1
   - Body: `{"patient_id": 1, "chest_pain": 2, "breath_problems": 1, "cold_sweat": true}`
   - Expected: 201 Created, symptom ID returned
2. Verify symptom is linked to patient
   - GET /api/patients/1
   - Expected: Patient details include symptoms
3. Update symptom severity
   - PUT /api/symptoms/<id> with `{"chest_pain": 3}`
   - Expected: 200 OK, updated value
4. Take screenshot of symptom form
5. Attach evidence to Task T52

#### Task 53: T3.6 – Update Wiki
Add symptoms documentation to Wiki

---

### User Story 26: US-M4 – Radiography & Medical Exams Entry

#### Task 54: T4.1 – Create Radiography Model
**Status**: ✅ Already implemented - `RadioImage` model (lines 43-50)

#### Task 55: T4.2 – API Endpoints for Exams
**Status**: ✅ POST /api/exams implemented (line 397)

**Add GET endpoint**:

```python
@app.route('/api/exams/<int:patient_id>', methods=['GET'])
def get_patient_exams(patient_id):
    """Get all exams for a patient."""
    if 'user_id' not in session:
        return jsonify({'error': 'Non authentifié'}), 401
    
    try:
        exams = RadioImage.query.filter_by(patient_id=patient_id).all()
        
        return jsonify([{
            'id': e.id,
            'patient_id': e.patient_id,
            'ecg': e.ecg,
            'mri': e.mri,
            'pulse_rate': e.pulse_rate,
            'tcho': e.tcho,
            'fbs': e.fbs,
            'echographie': e.echographie,
            'created_at': e.created_at
        } for e in exams]), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
```

#### Task 56: T4.3 – Validation Rules
Add validation for exam data (ECG: 0-1, MRI: 0-1, TCHO: 0-50, etc.)

#### Task 57: T4.4 – Frontend Exam Form
Create UI for exam entry

#### Task 58: T4.5 – Unit Test Exams API
Create `tests/test_exams.py`

#### Task 59: T4.6 – Manual Test & Wiki
**Test Case**: TC-T59 - Submit Medical Exam Data

---

### User Story 27: US-M5 – Automated Heart Attack Diagnosis

**Status**: ✅ Core logic exists in `eca_rules.py`

**API**: POST /api/diagnose/<patient_id> (line 416)

**Test**: `tests/test_eca_rules.py` (already implemented)

---

## 🎯 SPRINT 3 - ADDITIONAL FEATURES

### User Story 28: US-M6 – Patient Portal
Create patient-facing view of records

### User Story 29: US-M7 – Manual Test Cases & Bug Tracking
Execute all test cases, file bugs

### User Story 31: US-C1 – Admin Dashboard
Statistics and analytics

### User Story 32: US-C2 – Doctor Management
CRUD for doctor users

### User Story 33: US-C3 – Export Medical Report
PDF generation

---

## 📊 TASK EXECUTION CHECKLIST

### Immediate Actions (Today)

- [ ] **T36**: Commit initial project structure
- [ ] **T40**: Verify auth unit tests pass
- [ ] **T41**: Create Wiki authentication page
- [ ] **T43**: Add PUT /api/patients/<id> endpoint
- [ ] **T46**: Add update_patient test case
- [ ] **T47**: Document Patient entity in Wiki
- [ ] **US30**: Execute Azure CLI commands to create resources

### Week 1 Tasks

- [ ] **T38**: Implement password reset
- [ ] **T39**: Enhance login form UI
- [ ] **T45**: Add patient validation
- [ ] **T50**: Add PUT /api/symptoms endpoint
- [ ] **T52**: Create and execute symptom test cases
- [ ] **T55**: Add GET /api/exams endpoint

### Week 2 Tasks

- [ ] **T56-T59**: Complete radiography tasks
- [ ] **US27**: Test and document diagnosis algorithm
- [ ] **US29**: Execute full manual test suite
- [ ] Create bugs for any failures

---

## 🔗 AZURE DEVOPS LINKS

- **Boards**: https://dev.azure.com/[YOUR_ORG]/ING4_PRG1_PO_REZAIGUIA_G5/_boards
- **Repos**: https://dev.azure.com/[YOUR_ORG]/ING4_PRG1_PO_REZAIGUIA_G5/_git
- **Pipelines**: https://dev.azure.com/[YOUR_ORG]/ING4_PRG1_PO_REZAIGUIA_G5/_build
- **Test Plans**: https://dev.azure.com/[YOUR_ORG]/ING4_PRG1_PO_REZAIGUIA_G5/_testPlans

---

## 📝 BRANCH NAMING REFERENCE

| Task ID | Branch Name | Status |
|---------|-------------|--------|
| T36 | feature/T36-project-structure | ✅ Ready |
| T37 | feature/T37-login-logout-api | ✅ Ready |
| T38 | feature/T38-password-reset | ⚠️ To implement |
| T39 | feature/T39-frontend-login | ✅ Ready |
| T40 | feature/T40-unit-test-auth | ✅ Ready |
| T41 | feature/T41-auth-wiki | ⚠️ To implement |
| T42 | feature/T42-patient-model | ✅ Ready |
| T43 | feature/T43-patient-crud-api | ⚠️ Needs PUT |
| T44 | feature/T44-patient-form-ui | ✅ Ready |
| T45 | feature/T45-patient-validation | ⚠️ To implement |
| T46 | feature/T46-patient-unit-tests | ⚠️ Add UPDATE test |
| T47 | feature/T47-patient-wiki | ⚠️ To implement |
| T48 | feature/T48-symptom-model | ✅ Ready |
| T49 | feature/T49-symptom-patient-link | ✅ Ready |
| T50 | feature/T50-symptom-api | ⚠️ Needs PUT |
| T51 | feature/T51-symptom-ui | ⚠️ To implement |
| T52 | feature/T52-symptom-tests | ⚠️ To implement |
| T53 | feature/T53-symptom-wiki | ⚠️ To implement |
| T54 | feature/T54-radio-model | ✅ Ready |
| T55 | feature/T55-exam-api | ⚠️ Needs GET |
| T56 | feature/T56-exam-validation | ⚠️ To implement |
| T57 | feature/T57-exam-ui | ⚠️ To implement |
| T58 | feature/T58-exam-unit-tests | ⚠️ To implement |
| T59 | feature/T59-exam-manual-tests | ⚠️ To implement |

---

**Next Update**: After Sprint 1 completion
