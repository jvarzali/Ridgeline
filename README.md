# Ridgeline

![CI](https://github.com/jvarzali/ridgeline/actions/workflows/ci.yml/badge.svg)

A web app for planning Cascades climbs: terrain-aware routing over real elevation data, mountain conditions, and alpenglow forecasts. Focused on the I-90 corridor (Snoqualmie Pass) and the Mount Rainier area.

> **Status:** early development. Project setup, CI, and data-source verification are done; the terrain pipeline is next.

## What works so far

- **Monorepo with CI:** a Next.js + TypeScript frontend and a Python terrain pipeline, both tested on every push with GitHub Actions (Vitest, type check, pytest).
- **Elevation data:** a windowed download of USGS 3DEP 1/3 arc-second (~10 m) elevation data for a test area around Snoqualmie Pass. It fetches only the needed ~35 MB from a ~450 MB source tile over HTTP range requests.
- **Verified data sources:** real responses from the NWS forecast API, NRCS SNOTEL, the NWAC avalanche forecast API, and OpenStreetMap (Overpass), saved as test fixtures. Findings are documented in [`docs/apis.md`](docs/apis.md) and [`docs/terrain.md`](docs/terrain.md).

## Planned

- 3D terrain view with slope-angle shading
- Least-cost routing (A* in a Web Worker) with an elevation profile and hiking time estimate
- Per-peak conditions: summit-elevation forecast, snow depth, avalanche danger, trip report links
- Alerts when a peak looks good for an upcoming day
- Sunrise and alpenglow prediction on a chosen face, using terrain shadows

## Repository layout

```
apps/web/          Next.js app (TypeScript, Tailwind, Vitest)
pipeline/          Python terrain pipeline (rasterio, numpy, pytest)
services/ingest/   Scheduled data ingestion (planned)
fixtures/          Saved API responses used in tests
docs/              API notes and terrain data notes
```

## Running locally

**Web app**
```bash
cd apps/web
npm install
npm run dev        # http://localhost:3000
npm test
```

**Terrain pipeline** (Python 3.12+)
```bash
cd pipeline
python -m venv .venv
source .venv/bin/activate        # Windows (Git Bash): source .venv/Scripts/activate
pip install -e ".[dev]"
pytest
python -m ridgeline_terrain.download   # fetches the test-area DEM into data/ (not committed)
```

## Data sources

- Elevation: [USGS 3DEP](https://www.usgs.gov/3d-elevation-program)
- Weather forecasts: [National Weather Service API](https://www.weather.gov/documentation/services-web-api)
- Snow data: [NRCS SNOTEL](https://www.nrcs.usda.gov/programs-initiatives/sswsf-snow-survey-and-water-supply-forecasting-program)
- Avalanche forecasts: [Northwest Avalanche Center](https://nwac.us) via avalanche.org
- Peaks and trails: © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors

Trip reports are linked to, not copied.