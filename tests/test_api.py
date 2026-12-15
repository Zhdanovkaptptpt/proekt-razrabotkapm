## D09 - Тесты API
import pytest
from app import app
from models import db, User


@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            u = User(username='test', role='Manager')
            u.set_password('pass123')
            db.session.add(u)
            db.session.commit()
        yield client


def test_login_success(client):
    """Тест 1: успешный вход"""
    r = client.post('/api/login', json={'username': 'test', 'password': 'pass123'})
    assert r.status_code == 200
    assert 'token' in r.get_json()


def test_login_wrong_password(client):
    """Тест 2: неверный пароль"""
    r = client.post('/api/login', json={'username': 'test', 'password': 'bad'})
    assert r.status_code == 401


def test_get_tasks_without_token(client):
    """Тест 3: без токена → 401"""
    r = client.get('/api/tasks')
    assert r.status_code == 401


def test_get_tasks_with_token(client):
    """Тест 4: с токеном → 200"""
    login = client.post('/api/login', json={'username': 'test', 'password': 'pass123'})
    token = login.get_json()['token']
    r = client.get('/api/tasks', headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200


def test_get_projects(client):
    """Тест 5: получение проектов"""
    login = client.post('/api/login', json={'username': 'test', 'password': 'pass123'})
    token = login.get_json()['token']
    r = client.get('/api/projects', headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200