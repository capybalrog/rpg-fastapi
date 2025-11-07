import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.v1.endpoints.dice import router


@pytest.fixture(scope="module")
def app():
    """Создаёт экземпляр FastAPI приложения с подключённым роутером."""
    app = FastAPI()
    app.include_router(router)
    return app


@pytest.fixture(scope="module")
def client(app: FastAPI) -> TestClient:
    """Создаёт тестовый клиент для FastAPI приложения."""
    return TestClient(app)
