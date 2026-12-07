# Terrain data

## Source DEM
- **Dataset:** USGS 3DEP 1/3 arc-second, tile `n48w122` (47–48°N, 121–122°W). Tiles are named by their NW corner.
- **URL:** `https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/13/TIFF/current/n48w122/USGS_13_n48w122.tif` (~450 MB).
- **Access:** windowed HTTP read via GDAL `/vsicurl/`, downloading only the bbox (`python -m ridgeline_terrain.download`).
- **Test bbox:** W -121.55, S 47.30, E -121.25, N 47.55. rasterio order (W,S,E,N) ≠ Overpass order (S,W,N,E).

## Properties (inspected <date>)
- CRS: <...>  | dtype: <...>  | nodata: <...> (masked cells in bbox: <N>)
- Shape: <H> x <W>  | resolution: <...>° ≈ 7.0 m (E-W) x 10.3 m (N-S) at 47.4°N, so cells are **not square**. Reproject to UTM 10N before computing slope (1.2).
- Elevation range: <min>–<max> m. - Elevation range: 299.4–2321.2 m. Max is just east of Chimney Rock (West), the summit block of Chimney Rock (published ~7,700 ft ≈ 2,350 m, verify). The DEM reads ~30 m low on this spire vs ~2 m low on rounded Snoqualmie Mtn: 10 m cells average away sharp summits. Use hand-checked peak elevations for display, not the DEM.
- Sanity check vs OSM: Snoqualmie Mtn DEM <v> vs OSM 1913.5 (<diff>); Middle Chief DEM <v> vs OSM 2170 (<diff>).