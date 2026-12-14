from app import app


def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "OK"}


def test_count():
    client = app.test_client()
    response = client.get("/count")
    assert response.status_code == 200
    data = response.get_json()
    assert "count" in data
    assert data["count"] == 2
