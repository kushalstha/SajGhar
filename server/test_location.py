from fastapi.testclient import TestClient

import main

client = TestClient(main.app)


def test_location_is_fixed_to_kathmandu():
    response = client.get("/settings/location")

    assert response.status_code == 200
    assert response.json() == {
        "country_code": "NP",
        "country": "Nepal",
        "city": "Kathmandu",
        "lat": 27.7172,
        "lon": 85.3240,
    }


def test_save_location_always_keeps_kathmandu():
    response = client.put(
        "/settings/location",
        json={"city": "London", "country_code": "GB"},
    )

    assert response.status_code == 200
    assert response.json()["city"] == "Kathmandu"
    assert response.json()["country"] == "Nepal"


def test_weather_always_uses_kathmandu(monkeypatch):
    async def get_weather(lat, lon):
        assert (lat, lon) == (27.7172, 85.3240)
        return {"current": {"temp": 12}, "daily": []}

    monkeypatch.setattr(main, "get_weather", get_weather)

    response = client.get("/weather")

    assert response.status_code == 200
    assert response.json()["location"] == {
        "city": "Kathmandu",
        "country": "Nepal",
    }
