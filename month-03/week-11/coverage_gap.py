import geopandas as gpd
import matplotlib.pyplot as plt

wards = gpd.read_file("data/processed/wards.gpkg", layer="wards").to_crs(epsg=32631)
facilities = gpd.read_file("data/processed/facilities.gpkg", layer="facilities").to_crs(epsg=32631)
wards["area_km2"] = wards.area / 1_000_000

reach = facilities[["geometry"]].copy()
reach ["geometry"] = reach.buffer(2000)
reach = reach.dissolve()

uncovered = gpd.overlay(wards, reach, how="difference")
uncovered["uncovered_km2"] = uncovered.area / 1_000_000

gaps = uncovered[["ward_name", "uncovered_km2"]]
result = wards.merge(gaps, on="ward_name", how="left")
result["uncovered_km2"] = result["uncovered_km2"].fillna(0)
share = result["uncovered_km2"] / result["area_km2"] * 100
result["uncovered_pct"] = share.round(1)
print(result[["ward_name", "area_km2", "uncovered_km2", "uncovered_pct"]].round(2))

uncovered.to_file("data/processed/uncovered_by_wards.gpkg",layer = "uncovered")
fig, ax = plt.subplots(figsize=(10,10))
gaps = uncovered.dissolve()
gaps["gap"] = "Areas not coverd by wards"
print(gaps)
wards.boundary.plot(ax=ax, color="lightblue",linewidth=2)
gaps.plot(ax=ax, column="gap",legend=True,linewidth=2)
plt.title("Areas not covered by wards")

plt.savefig("month-03/week-11/uncovered_by_wards.png")
plt.show()
print("figure shaved in month-03/week-11/uncovered_by_wards.png")
