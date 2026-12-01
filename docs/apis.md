# External APIs

## NWS (api.weather.gov)

- **Auth:** none. A `User-Agent` header identifying the app is required.
- **Step 1:** `GET /points/{lat},{lon}` (max 4 decimal places) gives the office and grid cell.
  - Snoqualmie Pass (47.4245, -121.4134) is office `SEW`, grid `152,54`.
  - The point-to-grid mapping rarely changes, so cache it per peak instead of calling /points every time.
- **Step 2:** `GET /gridpoints/SEW/152,54` gives raw forecast data (skyCover, temperature, wind, precipitation, ...).
  - Times are ISO 8601 *intervals*, e.g. `2026-11-30T13:00:00+00:00/PT1H`: a start time (UTC) plus a duration. Durations vary by field and period (PT1H, PT3H, ...), so the parser must expand each interval into hours.
  - `skyCover` is in `wmoUnit:percent`.
  - Grid cell elevation: 940.9 m (`wmoUnit:m`). **This is the average for a 2.5 km cell, not a summit.**
  - Snoqualmie Mountain (~1,945 m summit) → grid `SEW <x>,<y>`, cell elevation 1,482 m: forecast is ~460 m below the summit, so temperatures may be ~3 °C too warm (standard lapse rate ~6.5 °C/km). The conditions page needs an elevation adjustment, clearly labeled as an estimate.
- **Other endpoints:** `/gridpoints/SEW/152,54/forecast` (12 h text periods) and `/gridpoints/SEW/152,54/forecast/hourly`.
- **Fixtures:** `fixtures/nws/{points,forecast,forecast-hourly,gridpoints}-snoqualmie.json`, captured 2026-11-30.