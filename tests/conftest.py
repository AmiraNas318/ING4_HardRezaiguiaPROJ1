"""
Pytest configuration and fixtures for Heart Attack application tests.
"""
import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app as flask_app, db as _db


@pytest.fixture
def app():
    """Create and configure a test instance of the application."""
    flask_app.config.update({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
        'SECRET_KEY': 'test-secret-key',
        'WTF_CSRF_ENABLED': False
    })
    
    with flask_app.app_context():
        _db.create_all()
        yield flask_app
        _db.session.remove()
        _db.drop_all()


@pytest.fixture
def client(app):
    """Test client for making requests."""
    return app.test_client()


@pytest.fixture
def runner(app):
    """Test CLI runner."""
    return app.test_cli_runner()


@pytest.fixture
def auth_headers(client):
    """Helper fixture to get authenticated session."""
    # Login as admin
    response = client.post('/login_api', json={
        'email': 'admin@cardiocare.com',
        'password': 'admin123'
    })
    return {'Content-Type': 'application/json'}
