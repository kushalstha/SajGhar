export default function WeatherBadge({ weather, error }) {
  if (error) {
    return (
      <div className="wx-badge" aria-live="polite">
        <span className="wx-note">Weather unavailable</span>
      </div>
    );
  }
  if (!weather) {
    return (
      <div className="wx-badge" aria-live="polite">
        <span className="wx-note">Loading weather…</span>
      </div>
    );
  }

  const c = weather.current;
  const place = weather.location
    ? `${weather.location.city}, ${weather.location.country}`
    : c.city;
  return (
    <div className="wx-badge" aria-live="polite">
      <span className="wx-place">{place} · {c.description}</span>
      <span className="wx-temp">{c.temp}°</span>
    </div>
  );
}