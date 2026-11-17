## Week 11: Coordinate reference systems and spatial operations in code
- to_crs(EPSG no.) : to change projection of a layer
- layer.estimate_utm_crs() : suggested UTM zone projection for a layer
- set_crs(EPSG no.) : to change the CRS lebel of a layer in case of undefined CRS
- spatial predicates: spatial joins 'within', 'contains', 'intesects', 'touches' 
- spatial operationms: buffer, spatial join (count), overlay, clip, dissolve, nearest
valid and invalid geometry: check with layer.is_valid() and repair with layer.make_valid() equivalent to QGIS fix geometries.

## CRS and spatial operations on the project data

- my_crs.py : checking the CRS of Shebelle_sub_basins.gpkg which is EPSG:4326
the suggested UTM CRS for the layer from layer.estimate_utm_crs() is EPSG:32638
CRS of the layer is reprojected to the suggested CRS using layer.to_crs(epsg=32638)
- my_count.py counts water points in each sub basin and group by 'Sub_basins'; total no. of points and counts are equal
- my_reach.py calculates 2km buffer from each water points which is assumed as water coverage from the given source and maps the combined water points coverage of the basin (my_water_source_coverage_map.png). Coverage by a given water point is dependent on its productivity (discharge) and 2km is approximate extimation
- my_validity.py check if the Shebelle sub-basin polygons are valid (all the five plolygons are valid)

# Limitation
water source coverage mapping is done by taking 2km buffer from each water source, howerver the coverage distance varies based on source type, productivity(yield), applied technology, settlement condition, etc