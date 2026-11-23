import os
import time
from collections import Counter
from datetime import datetime, timezone

import httpx
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE = "https://api.openweathermap.org/data/2.5"
GEOCODING_BASE = "https://api.openweathermap.org/geo/1.0"
CACHE_SECONDS = 600  # reuse results for 10 minutes
_cache = {}


class WeatherError(Exception):
    pass


async def geocode_city(city, country_code):
    if not API_KEY:
        raise WeatherError("OPENWEATHER_API_KEY is missing from server/.env")
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(
                f"{GEOCODING_BASE}/direct",
                params={
                    "q": f"{city},{country_code}",
                    "limit": 5,
                    "appid": API_KEY,
                },
            )
    except httpx.HTTPError:
        raise WeatherError("Could not reach OpenWeatherMap")
    if response.status_code != 200:
        raise WeatherError(f"OpenWeatherMap returned {response.status_code}")

    matches = [
        result
        for result in response.json()
        if result.get("country", "").upper() == country_code.upper()
    ]
    if not matches:
        return None

    result = matches[0]
    return {
        "city": result["name"],
        "lat": result["lat"],
        "lon": result["lon"],
    }


async def _get(path, lat, lon):
    if not API_KEY:
        raise WeatherError("OPENWEATHER_API_KEY is missing from server/.env")
    params = {"lat": lat, "lon": lon, "units": "metric", "appid": API_KEY}
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            r = await client.get(f"{BASE}/{path}", params=params)
    except httpx.HTTPError:
        raise WeatherError("Could not reach OpenWeatherMap")
    if r.status_code != 200:
        raise WeatherError(f"OpenWeatherMap returned {r.status_code}")
    return r.json()


def build_current(data):
    w = data["weather"][0]
    return {
        "city": data.get("name", ""),
        "temp": round(data["main"]["temp"]),
        "feels_like": round(data["main"]["feels_like"]),
        "humidity": data["main"]["humidity"],
        "wind_kmh": round(data["wind"]["speed"] * 3.6),
        "condition": w["main"],
        "description": w["description"].capitalize(),
    }


def build_daily(forecast):
    """Turn the 3-hourly forecast list into one entry per local day."""
    offset = forecast["city"].get("timezone", 0)
    days = {}
    for entry in forecast["list"]:
        local = datetime.fromtimestamp(entry["dt"] + offset, tz=timezone.utc)
        days.setdefault(local.date().isoformat(), []).append(entry)

    daily = []
    for key in sorted(days):
        entries = days[key]
        temps = [e["main"]["temp"] for e in entries]
        conditions = Counter(e["weather"][0]["main"] for e in entries)
        daily.append(
            {
                "date": key,
                "weekday": datetime.fromisoformat(key).strftime("%a"),
                "min": round(min(temps)),
                "max": round(max(temps)),
                "condition": conditions.most_common(1)[0][0],
                "rain_chance": round(max(e.get("pop", 0) for e in entries) * 100),
            }
        )
    return daily


async def get_weather(lat, lon):
    key = (round(lat, 2), round(lon, 2))
    hit = _cache.get(key)
    if hit and time.time() - hit[0] < CACHE_SECONDS:
        return hit[1]

    current = await _get("weather", lat, lon)
    forecast = await _get("forecast", lat, lon)
    data = {
        "current": build_current(current),
        "daily": build_daily(forecast)[:5],
    }
    _cache[key] = (time.time(), data)
    return data