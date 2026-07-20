import pytest
import httpx


@pytest.mark.anyio
async def test_search():
    async with httpx.AsyncClient(base_url="http://localhost:8000") as client:
        response = await client.post("/search", json={"query": "новости"})
        print(response.json())
        assert response.status_code == 200
        data = response.json()
        assert "results" in data


@pytest.mark.anyio
async def test_delete_not_found():
    async with httpx.AsyncClient(base_url="http://localhost:8000") as client:
        response = await client.delete("/documents/nonexistent-id")
        assert response.status_code == 404


@pytest.mark.anyio
async def test_delete_existing():
    async with httpx.AsyncClient(base_url="http://localhost:8000") as client:
        # сначала ищем чтобы получить id
        search_response = await client.post("/search", json={"query": "новости"})
        doc_id = search_response.json()["results"][0]["id"]

        # удаляем
        delete_response = await client.delete(f"/documents/{doc_id}")
        assert delete_response.status_code == 204

        # проверяем что документ удален
        search_again = await client.post("/search", json={"query": "новости"})
        ids = [r["id"] for r in search_again.json()["results"]]
        assert doc_id not in ids