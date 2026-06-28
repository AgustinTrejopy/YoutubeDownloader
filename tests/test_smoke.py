from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_index_loads():
    res = client.get("/")
    assert res.status_code == 200
    assert "YouTube Downloader" in res.text


def test_analyze_rejects_invalid_url():
    res = client.post("/analyze", json={"url": "no-es-una-url"})
    assert res.status_code == 400
    assert res.json()["detail"]["error"] == "InvalidUrlError"


def test_status_unknown_job_returns_404():
    res = client.get("/status/inexistente")
    assert res.status_code == 404
