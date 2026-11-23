import { symbolFor } from "./weatherIcons.js";

export default function WeekForecast({ weather, error, onOpenPlanner }) {
  return (
    <aside className="today-plan-card">
      <p className="today-kicker">Plan ahead</p>
      <div className="today-summary-heading">
        <h3>Your week</h3>
        <button type="button" onClick={onOpenPlanner}>
          Open planner <span aria-hidden="true">→</span>
        </button>
      </div>

      {error && <p className="wx-note">Weather unavailable: {error}</p>}
      {!error && !weather && <p className="wx-note">Loading…</p>}

      {weather && (
        <ul className="wx-list" aria-label="Five-day weather forecast">
          {weather.daily.map((d) => (
            <li
              key={d.date}
              title={`${d.min}° to ${d.max}°, ${d.rain_chance}% chance of rain`}
            >
              <span>{d.weekday}</span>
              <span className="wx-icon" aria-label={d.condition}>
                {symbolFor(d.condition)}
              </span>
              <span className="wx-low">{d.min}°</span>
              <span>{d.max}°</span>
            </li>
          ))}
        </ul>
      )}
    </aside>
  );
}