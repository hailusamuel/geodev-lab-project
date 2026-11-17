import pandas as pd
import geopandas as gpd

sub_basin = gpd.read_file("data/raw/Shebelle_sub_basins.gpkg", layer="shebele_basin").to_crs(epsg=32638)
water_pts = pd.read_csv("Shebelle_waterpoints.csv")
water_pts_df = gpd.GeoDataFrame(water_pts, geometry=gpd.points_from_xy(water_pts.X, water_pts.Y), crs="EPSG:32638")

print("Number of water points in Shebelle sub-basins:", len(water_pts_df))
counts = gpd.sjoin(water_pts_df, sub_basin, how="inner", predicate="within").groupby("Sub_basin").size().reset_index(name="water_point_count")
print(counts)
sub_basin.merge(counts, on="Sub_basin", how="left").fillna(0).to_file("data/processed/Shebelle_sub_basins_with_water_counts.gpkg", layer="sub_basin_wpt_counts")
print("Total water points counted:", counts["water_point_count"].sum())