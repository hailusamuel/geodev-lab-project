"""Month 3 pipel;ine: from raw data to an analysis-ready ward dataset.

Run from root of your repository:
uv run month-03/week-14/pipeline.py"""

import logging
import time
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

import ward_tools as wt

#----------settings: the only part you edit for your own project----------
SUBASIN = Path("data/raw/Shebelle_sub_basins.gpkg")
SUBASIN_LAYER = "shebele_basin"
WATERPOINTS_CSV = Path("Shebelle_waterpoints.csv")
POPULATION_CSV = Path("Shebelle_pop.csv")
WORLD_POP = Path("data/raw/shebelle_pop.tif")
#NDVI = Path("data/processed/ndvi.tif")
WORKING_CRS = "EPSG:32638"
REACH_M = 20000
OUT_DIR = Path("month-03/week-14/my_output")
#---------------------------------------------------------------------------

OUT_DIR.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)s  %(message)s",
    handlers=[
        logging.FileHandler(OUT_DIR / "pipeline.log", mode="w"),
        logging.StreamHandler(),
    ]
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)
log = logging.getLogger("pipeline")

def load():
    """Read every input and report how many rows each one has"""
    sub_basin = wt.load_layer(SUBASIN, SUBASIN_LAYER)
    waterpoints = wt.load_points_from_my_csv(WATERPOINTS_CSV)
    population = pd.read_csv(POPULATION_CSV)
    log.info("Loaded %d sub_basin, %d waterpoints, %d population rows", len(sub_basin), len(waterpoints), len(population))
    return sub_basin, waterpoints, population

def prepare(sub_basin, waterpoints):
    """Put both vector layers in the working CRS with valid geometry."""
    sub_basin = wt.prepare(sub_basin,WORKING_CRS)
    waterpoints = wt.prepare(waterpoints, WORKING_CRS)
    log.info("Reprojected everything to %s", WORKING_CRS)
    return sub_basin, waterpoints

def analyse(sub_basin, waterpoints, population):
    """Add one indicator column at a time, then join the population table."""
    sub_basin["area_km2"] = (sub_basin.area/1_000_000).round(2)
    sub_basin = wt.count_points(sub_basin, waterpoints, "Sub_basin", "wpts")
    sub_basin = wt.nearest_distance_km(sub_basin, waterpoints, "nearest_km")
    sub_basin = wt.percent_beyound(sub_basin, waterpoints, REACH_M, "pct_beyound_20km")
    sub_basin = wt.zonal_sum(sub_basin, WORLD_POP, "total_pop", decimals=0)
    #sub_basin = wt.zonal_mean(wards, NDVI, "mean_ndvi", decimals=3)

    sub_basin["join_key"] = sub_basin["Sub_basin"].apply(wt.clean_name)
    population["join_key"] = population["Sub_basin"].apply(wt.clean_name)
    sub_basin = sub_basin.merge(
        population[["join_key", "QGIS_POP_sum"]], on="join_key", how="left"
    )
    matched = sub_basin["QGIS_POP_sum"].notna().sum()   
    if matched < len(sub_basin):
        log.warning("Population matched only %d of %d sub_basin", matched, len(sub_basin))
    sub_basin = sub_basin.drop(columns="join_key")
    log.info("Analysis complete")
    return sub_basin
def check(sub_basin, waterpoints):
    "Test results against things that must be true, and warn if not."
    counted = sub_basin["wpts"].sum()
    if counted != len(waterpoints):
        outside = len(waterpoints) - counted
        log.warning("%d waterpoints fall outside every ward",outside)
    else:
        log.info("Check passed: all %d waterpoints counted once", counted)

    pct = sub_basin["pct_beyound_20km"]
    if ((pct<0) |(pct>100)).any():
        log.warning("Some percentages are outdise 0 to 100")
    else:
        log.info("Check passed: every percentage is between 0 and 100")


def export(sub_basin, waterpoints):
    """Write the dataset, a table and a map into the output folder."""
    sub_basin.to_file(OUT_DIR/"sub_basin_indicators.gpkg", layer="sub_basin_indicators")
    table = sub_basin.drop(columns="geometry")
    table.to_csv(OUT_DIR/"sub_basin_indicators.csv",index=False)

    fig, ax = plt.subplots(figsize=(8,10))
    sub_basin.plot(ax=ax, column="pct_beyound_20km", cmap="YlOrRd", legend=True,edgecolor="#037E8E", legend_kwds={"label":"% of sub-basin beyound 20 km"})
    waterpoints.plot(ax=ax, color="#0B1F33", markersize=10)
    ax.set_title("Water point reach by sub-basins")
    ax.set_axis_off()
    fig.savefig(OUT_DIR/"waterpoints reach map.png", dpi=150, bbox_inches="tight")
    log.info("Wrote outputs to %s", OUT_DIR)

def main():
    """Run the five stages in order: this is the table of contents."""
    start = time.perf_counter()
    sub_basin, waterpoints, population = load()
    sub_basin, waterpoints = prepare(sub_basin,waterpoints)
    sub_basin = analyse(sub_basin, waterpoints, population)
    check(sub_basin, waterpoints)
    export(sub_basin, waterpoints)
    log.info("Pipeline finished in %.1f seconds", time.perf_counter() - start)
    
if __name__ =="__main__":
    main()
