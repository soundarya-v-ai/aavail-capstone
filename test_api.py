from app import app

def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"

def test_predict_endpoint():
    client = app.test_client()
    response = client.get("/predict?country=united_kingdom&date=2019-08-01")
    assert response.status_code == 200
    data = response.get_json()
    assert data["country"] == "united_kingdom"
    assert data["date"] == "2019-08-01"
