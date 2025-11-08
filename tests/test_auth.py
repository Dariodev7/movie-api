import pytest
from httpx import AsyncClient
from src.main import app

@pytest.mark.anyio
async def test_register_login():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Registrar usuário
        r = await ac.post("/auth/register", json={"name":"Test","email":"test@test.com","password":"123456"})
        assert r.status_code == 200
        # Login
        r2 = await ac.post("/auth/login", json={"name":"Test","email":"test@test.com","password":"123456"})
        assert r2.status_code == 200
        assert "access_token" in r2.json()
