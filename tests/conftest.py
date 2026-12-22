import pytest
from fastapi.testclient import TestClient

from ai_chat_assistant.main import app


@pytest.fixture(scope="module")
def client():
    """提供一个跨用例复用的 TestClient（底层基于 httpx）。"""
    with TestClient(app) as c:
        yield c
