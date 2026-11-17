import geopandas as gpd

sub_basin = gpd.list_layers("data/raw/Shebelle_sub_basins.gpkg")
print("Layers in Shebelle_sub_basins.gpkg:", sub_basin)

shebelle_sub = gpd.read_file("data/raw/Shebelle_sub_basins.gpkg", layer="shebele_basin")
print("Shebelle basins CRS:", shebelle_sub.crs)

print("Suggested UTM:", shebelle_sub.estimate_utm_crs())
shebelle_sub_utm = shebelle_sub.to_crs(epsg=32638)
shebelle_sub_utm["area_km2"] = round (shebelle_sub_utm.area / 1_000_000, 2)
print(shebelle_sub_utm[["Sub_basin", "area_km2"]])