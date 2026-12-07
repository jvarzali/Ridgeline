"""Fetch a 3DEP 1/3 arc-second DEM window for a bounding box."""
from pathlib import Path

import rasterio
from rasterio.windows import from_bounds

TILE_URL = (
    "https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/13/TIFF/"
    "current/n48w122/USGS_13_n48w122.tif"
)

# rasterio order: (west, south, east, north). Overpass uses (south, west, north, east)!
TEST_BBOX = (-121.55, 47.30, -121.25, 47.55)


def fetch_dem(src_path: str, bbox: tuple[float, float, float, float], out_path: Path) -> Path:
    """Read only the bbox window from src_path (local file or /vsicurl/ URL) and save it."""
    with rasterio.open(src_path) as src:
        window = from_bounds(*bbox, transform=src.transform).round_offsets().round_lengths()
        data = src.read(1, window=window)
        profile = src.profile.copy()
        profile.update(
            driver="GTiff",
            height=data.shape[0],
            width=data.shape[1],
            transform=src.window_transform(window),
            compress="deflate",
        )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with rasterio.open(out_path, "w", **profile) as dst:
        dst.write(data, 1)
    return out_path


if __name__ == "__main__":
    out = fetch_dem(f"/vsicurl/{TILE_URL}", TEST_BBOX, Path("data/dem/snoqualmie_13.tif"))
    print("wrote", out)