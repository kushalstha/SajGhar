# SajGhar
Intelligent wardrobe management and AR smart mirror (6CS007).
- client/ : React + Vite
- server/ : FastAPI

## OpenWeather setup

The dashboard's weather badge and five-day forecast use the FastAPI `/weather`
endpoint with Kathmandu, Nepal as the fixed location.

Create an OpenWeather API key with access to current weather, five-day forecast,
and geocoding, then add it to `server/.env`:

```env
OPENWEATHER_API_KEY=your_api_key
```

Keep the key on the server; do not add it to the client or commit the `.env`
file. Kathmandu, Nepal is used for every account. Start/restart the API after
adding the key, then sign in and open the dashboard.
