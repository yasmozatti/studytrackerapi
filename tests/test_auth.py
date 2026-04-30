import pytest

@pytest.mark.asyncio
async def test_register_and_login(client):
    res = await client.post("/api/v1/auth/register", json={"email": "user@test.com", "password": "123456"})
    assert res.status_code == 201

    res = await client.post("/api/v1/auth/login", data={"username": "user@test.com", "password": "123456"})
    assert res.status_code == 200
    assert "access_token" in res.json()