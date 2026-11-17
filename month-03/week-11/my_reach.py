import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt

water_pts = pd.read_csv("Shebelle_waterpoints.csv")
water_pts_df = gpd.GeoDataFrame(water_pts, geometry=gpd.points_from_xy(water_pts.X, water_pts.Y), crs="EPSG:32638")


reach = water_pts_df[["geometry"]].copy()
reach["geometry"] = reach.buffer(2000)
reach = reach.dissolve()
reach["cover_area_km2"] = reach.area / 1_000_000
print("water points coverage area: ", round(reach["cover_area_km2"].sum(), 2))
print(reach)

basin = gpd.read_file("Shebelle_basin_boundary.gpkg", layer="Basin")
fig, ax = plt.subplots(figsize=(10, 10))
basin.boundary.plot(ax=ax, color="blue", linewidth=2)
reach.plot(ax=ax, color="red")
plt.title("Area covered by water sources in Shebelle Basin")
plt.savefig("month-03/week-11/my_water_source_coverage_map.png", dpi=150,bbox_inches="tight")

plt.show()
print("Map saved to month-03/week-11/my_water_source_coverage_map.png")