from main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_cities():
    response = client.get("/cities")
    assert response.status_code == 200
    assert response.json() == ["Seville"]


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]