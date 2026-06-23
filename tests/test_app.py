import json
import pytest
import sys
import os

# Ensure project root is on sys.path so tests can import `app` when pytest runs
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_index_loads(client):
    resp = client.get('/')
    assert resp.status_code == 200


def test_stats_endpoint(client):
    resp = client.get('/stats')
    assert resp.status_code == 200
    data = json.loads(resp.data)
    assert 'total_records' in data
    assert 'duplicate_records' in data
    assert 'clean_records' in data
