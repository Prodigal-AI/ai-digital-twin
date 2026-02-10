import pytest
import asyncio
import httpx
from httpx import AsyncClient
from ai_digital_twin.main import app
from ai_digital_twin.core.config import settings

@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@pytest.fixture
async def client():
    transport = httpx.ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

@pytest.fixture
def mock_agent_config():
    return {
        "name": "test-agent",
        "persona": "You are a test agent.",
        "tools": [],
        "policies": []
    }
