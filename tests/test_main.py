import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_root(client: AsyncClient):
    response = await client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello from Render Ready Backend!"}

@pytest.mark.asyncio
async def test_create_item(client: AsyncClient):
    response = await client.post(
        "/items/",
        json={"title": "Test Item", "description": "This is a test item"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Item"
    assert "id" in data

@pytest.mark.asyncio
async def test_read_items(client: AsyncClient):
    # Create an item first
    await client.post(
        "/items/",
        json={"title": "Test Item 2", "description": "Another test item"}
    )

    response = await client.get("/items/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    assert data[0]["title"] == "Test Item 2"
