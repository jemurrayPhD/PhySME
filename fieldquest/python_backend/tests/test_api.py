from fastapi.testclient import TestClient

from fieldquest.server import app

client = TestClient(app)


def test_health():
    r = client.get('/health')
    assert r.status_code == 200
    assert r.json()['status'] == 'ok'


def test_probe_endpoint():
    payload = {
        'charges': [{'q': 1.0, 'position': [0.0, 0.0, 0.0]}],
        'position': [1.0, 0.0, 0.0],
        'k': 1.0,
        'softening': 0.05,
    }
    r = client.post('/electrostatics/probe', json=payload)
    assert r.status_code == 200
    data = r.json()
    assert 'electric_field' in data and 'potential' in data
