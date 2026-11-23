const SYMBOLS = {
  Clear: "☀️",
  Clouds: "☁️",
  Rain: "🌧️",
  Drizzle: "☂️",
  Thunderstorm: "⚡",
  Snow: "❄️",
  Mist: "💨",
  Haze: "💨",
  Fog: "💨",
  Smoke: "💨",
  Dust: "💨",
};

export const symbolFor = (condition) => SYMBOLS[condition] || "○";