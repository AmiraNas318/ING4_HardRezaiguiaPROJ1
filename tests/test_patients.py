"""
Unit tests for patient management endpoints.
Tests CRUD operations for patient records.
"""
import pytest
from app import Patient, User, db
from werkzeug.security import generate_password_hash


@pytest.fixture
def authenticated_session(client, app):
    """Create authenticated session for API tests."""
    with app.app_context():
        admin = User.query.filter_by(email='admin@cardiocare.com').first()
        if not admin:
            admin = User(
                nom='Admin',
                prenom='Test',
                email='admin@cardiocare.com',
                password=generate_password_hash('admin123'),
                role='admin'
            )
            db.session.add(admin)
            db.session.commit()
    
    client.post('/login_api', json={
        'email': 'admin@cardiocare.com',
        'password': 'admin123'
    })
    return client


def test_get_patients_list(authenticated_session):
    """Test retrieving list of all patients."""
    response = authenticated_session.get('/api/patients')
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)


def test_create_patient(authenticated_session, app):
    """Test creating a new patient record."""
    patient_data = {
        'nom': 'Doe',
        'prenom': 'John',
        'age': 45,
        'sexe': 'M',
        'diabete': False,
        'problemes_pulmonaires': False,
        'autres_antecedents': 'None'
    }
    
    response = authenticated_session.post('/api/patients', json=patient_data)
    assert response.status_code in [200, 201]
    
    # Verify patient was created
    with app.app_context():
        patient = Patient.query.filter_by(nom='Doe', prenom='John').first()
        assert patient is not None
        assert patient.age == 45


def test_get_patient_by_id(authenticated_session, app):
    """Test retrieving a specific patient by ID."""
    # Create a patient first
    with app.app_context():
        patient = Patient(
            nom='Smith',
            prenom='Jane',
            age=50,
            sexe='F',
            diabete=True,
            problemes_pulmonaires=False,
            autres_antecedents='Hypertension',
            created_at='2025-01-01'
        )
        db.session.add(patient)
        db.session.commit()
        patient_id = patient.id
    
    response = authenticated_session.get(f'/api/patients/{patient_id}')
    assert response.status_code == 200
    data = response.get_json()
    assert data['nom'] == 'Smith'
    assert data['prenom'] == 'Jane'


def test_delete_patient(authenticated_session, app):
    """Test deleting a patient record."""
    # Create a patient first
    with app.app_context():
        patient = Patient(
            nom='ToDelete',
            prenom='Test',
            age=30,
            sexe='M',
            diabete=False,
            problemes_pulmonaires=False,
            created_at='2025-01-01'
        )
        db.session.add(patient)
        db.session.commit()
        patient_id = patient.id
    
    response = authenticated_session.delete(f'/api/patients/{patient_id}')
    assert response.status_code in [200, 204]
    
    # Verify patient was deleted
    with app.app_context():
        patient = Patient.query.get(patient_id)
        assert patient is None
