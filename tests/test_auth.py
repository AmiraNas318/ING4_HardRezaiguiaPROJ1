"""
Unit tests for authentication endpoints.
Tests user login, logout, and session management.
"""
import pytest
from werkzeug.security import generate_password_hash
from app import User, db


def test_login_with_valid_credentials(client, app):
    """Test login with valid admin credentials."""
    with app.app_context():
        # Ensure admin exists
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
    
    response = client.post('/login_api', json={
        'email': 'admin@cardiocare.com',
        'password': 'admin123'
    })
    
    assert response.status_code == 200
    data = response.get_json()
    assert data['message'] == 'Connexion réussie'
    assert data['role'] == 'admin'


def test_login_with_invalid_credentials(client):
    """Test login with incorrect password."""
    response = client.post('/login_api', json={
        'email': 'admin@cardiocare.com',
        'password': 'wrongpassword'
    })
    
    assert response.status_code in [401, 403]
    data = response.get_json()
    assert 'error' in data or 'message' in data


def test_login_with_nonexistent_user(client):
    """Test login with non-existent email."""
    response = client.post('/login_api', json={
        'email': 'nonexistent@test.com',
        'password': 'password123'
    })
    
    assert response.status_code in [401, 404]


def test_logout(client, app):
    """Test logout functionality."""
    # First login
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
    
    # Then logout
    response = client.get('/logout')
    assert response.status_code in [200, 302]
