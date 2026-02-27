import pytest
from src.app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home(client):
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert "message" in data
    assert data["version"] == "1.0.0"

def test_health(client):
    response = client.get('/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"

def test_get_data(client):
    response = client.get('/api/data')
    assert response.status_code == 200
    data = response.get_json()
    assert "data" in data
    assert len(data["data"]) == 5

def test_process_data(client):
    test_data = {"test": "data", "value": 123}
    response = client.post('/api/process', json=test_data)
    assert response.status_code == 200
    data = response.get_json()
    assert data["processed"] == True
    assert "input_length" in data

def test_process_data_no_data(client):
    response = client.post('/api/process')
    assert response.status_code == 400
    data = response.get_json()
    assert "error" in data