"""Reproject GeoPackage points to wgs84
Run from the root of your repository:
uv run month-03/week-13/my_batch.py"""

import logging
import time
from pathlib import Path

import geopandas as gpd
import pandas as pd

INPUT_FOLDER = Path("data/processed/lga_points")
OUTPUT_FOLDER = Path("data/processed/lga_points_wgs84")
SUMMARY_FILE = Path("month-03/week-13/my_batch_summary.csv")
LOG_FILE = Path("month-03/week-13/my_batch_run.log")
WGS84_CRS = "EPSG:4326"
OVERWRITE = False

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)


def process_one(gpkg_path):
    """Reproject a GeoPackage to wgs84."""
    output_path = OUTPUT_FOLDER / f"{gpkg_path.stem}.gpkg"
    if output_path.exists() and not OVERWRITE:
        logging.info(f"Skipping %s, output already exists", gpkg_path.name)
        return {"filename": gpkg_path.name, "status": "skipped","points": None}
    points = gpd.read_file(gpkg_path)
    points = points.to_crs(WGS84_CRS)
    points.to_file(output_path, layer="facilities")
    logging.info("Converted %s: %d points", gpkg_path.name, len(points))
    return {"file": gpkg_path.name, "status": "done", "points": len(points)}

def main():
    """Convert all geopackages in the input folder to wgs84."""
    start = time.perf_counter()
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    results = []
    for gpkg_path in sorted(INPUT_FOLDER.glob("*.gpkg")):
        try:
            results.append(process_one(gpkg_path))
        except Exception as error:
            logging.error("Failed on %s: %s", gpkg_path.name, error)
            results.append({"file": gpkg_path.name, "status": "failed", "points": None})
    summary = pd.DataFrame(results)
    summary["points"] = summary["points"].astype("Int64")
    summary.to_csv(SUMMARY_FILE, index=False)
    elapsed = time.perf_counter() - start
    logging.info("Finished %d files in %.1f seconds", len(results), elapsed)
    print(summary)


if __name__ == "__main__":
    main()



