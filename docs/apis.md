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

## SNOTEL (NRCS AWDB REST API)

- **Base:** `https://wcc.sc.egov.usda.gov/awdbRestApi/services/v1` (confirmed via swagger, 2026-12-01). No auth.
- **Station ID:** triplet `ID:STATE:NETWORK`, e.g. `672:WA:SNTL` = Olallie Meadows, <elevation> ft, (<lat>, <lon>).
- **Stations:** `GET /stations?stationTriplets=...&returnStationElements=true` returns metadata and the list of sensors.
- **Data:** `GET /data?stationTriplets=...&elements=SNWD,WTEQ,TOBS&duration=DAILY&beginDate=yyyy-MM-dd&endDate=yyyy-MM-dd`
  - Relative dates are also allowed (`beginDate=-14&endDate=0`, in units of `duration`).
  - Elements: SNWD = snow depth (<unit>), WTEQ = snow water equivalent (<unit>), TOBS = air temp (<unit>).
  - Shape: `[ { stationTriplet, data: [ { stationElement: { elementCode, storedUnitCode, ... }, values: [ { date, value } ] } ] } ]`.
  - `periodRef` defaults to `END`: daily values are stamped at the end of their period.
  - Data is **provisional**: values can be null or revised later, so the parser must allow nulls.
  - **Timestamps are local standard time (UTC−8, no DST)**, unlike NWS (UTC). Convert before comparing the two.
- **Caveats:** the swagger example values are wrong in places (lat and lon are identical), so trust the fixtures over the docs.
- **Nearby stations:** Olallie Meadows 672 (~4,010 ft), Stampede Pass, Tinkham Creek. All are well below the summits.
- **Fixtures:** `fixtures/snotel/station-672.json`, `fixtures/snotel/daily-672.json`, captured 2026-12-01.

## NWAC (avalanche.org public API)

- **Base:** `https://api.avalanche.org/v2/public` (verified by request, <date>). No auth.
- **Map layer:** `GET /products/map-layer/NWAC` returns a GeoJSON FeatureCollection, one feature per zone with an overall rating.
  - Snoqualmie Pass zone id: `<id>`. Property names: <list>.
- **Forecast:** `GET /product?type=forecast&center_id=NWAC&zone_id=<id>` returns the full forecast.
  - **Forecast:** `GET /product?type=forecast&center_id=NWAC&zone_id=<id>`
  - Top-level keys: id, published_time, expires_time, product_type, status, bottom_line, hazard_discussion, weather_discussion, forecast_avalanche_problems, danger, forecast_zone, ...
  - Times are UTC ISO 8601 (published 2026-12-01T02:00:00+00:00 = 6 PM PT the evening before; valid 24 h).
  - **`product_type` varies:** `forecast` (with ratings) or `summary` (early/late season, no ratings), even when requesting `type=forecast`. Branch on it.
  - `summary`: `danger: []`, `forecast_avalanche_problems: []`, `bottom_line` text only (seen 2026-12-01). Show "No rating issued", not an error.
  - `bottom_line` / `hazard_discussion` are **HTML**: strip or sanitize before rendering.
  - Per-band danger structure: TODO, capture a rated `forecast` once NWAC starts daily ratings.
- **Design note:** zones split into Lower/Middle/Upper bands. Store each peak's zone id **and** its band (summits are usually Upper) and show that band's rating, not the zone's overall rating.
- **Season:** daily forecasts only run in winter. Off-season responses still need to parse.
- **Attribution:** link back to NWAC's forecast page wherever a rating is shown. Check NWAC/avalanche.org terms before launch.
- **Fixtures:** `fixtures/nwac/map-layer.json`, `fixtures/nwac/forecast-snoqualmie.json`, captured <date>.