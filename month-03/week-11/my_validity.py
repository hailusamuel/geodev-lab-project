import geopandas as gpd


sub_basins = gpd.list_layers("data/raw/Shebelle_sub_basins.gpkg")
print(sub_basins)
sub_basins = gpd.read_file("data/raw/Shebelle_sub_basins.gpkg", layer = "shebele_basin")
print("Validity:", sub_basins.is_valid) # all the polygons are valid
#sub_basins["geometry"] = sub_basins.make_valid()
#print("Validity now:", sub_basins.is_valid.all())