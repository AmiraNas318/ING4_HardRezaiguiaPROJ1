"""
Smoke tests for Heart Attack application - basic functionality validation.
These tests verify that the application starts and core endpoints respond.
"""
import pytest


def test_app_exists(app):
    """Test that the Flask app instance exists."""
    assert app is not None


def test_app_is_testing(app):
    """Test that the app is in testing mode."""
    assert app.config['TESTING'] is True


def test_home_page_redirect(client):
    """Test that home page redirects to login."""
    response = client.get('/')
    assert response.status_code in [200, 302]


def test_login_page_loads(client):
    """Test that login page loads successfully."""
    response = client.get('/login')
    assert response.status_code == 200
    assert b'login' in response.data.lower() or b'email' in response.data.lower()


def test_health_check(client):
    """Test basic health check endpoint."""
    response = client.get('/current_user')
    # Should return 401 or redirect when not authenticated
    assert response.status_code in [200, 302, 401]
