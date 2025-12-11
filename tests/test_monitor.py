import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from backend.routes.monitor import router
import unittest.mock as mock

def test_get_system_info():
    with mock.patch('backend.routes.monitor.psutil') as mock_psutil:
        mock_psutil.cpu_percent.return_value = 25.5
        mock_psutil.virtual_memory.return_value.percent = 45.2
        mock_psutil.disk_usage.return_value.percent = 65.8

        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)
        response = client.get('/')
        assert response.status_code == 200
        data = response.json()
        assert data['cpu'] == 25.5
        assert data['ram'] == 45.2
        assert data['disk'] == 65.8