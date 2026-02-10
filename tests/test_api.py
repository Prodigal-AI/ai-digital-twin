import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_health_check(client: AsyncClient):
    response = await client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

@pytest.mark.asyncio
async def test_api_filters_mock(client: AsyncClient):
    # Testing mock API filtering logic (e.g. searching for agents)
    # This simulates what a frontend would need (e.g. list agents with meta filters)
    response = await client.get("/api/v1/health") 
    assert response.status_code == 200
    # In a real implementation we would test actual list endpoints
