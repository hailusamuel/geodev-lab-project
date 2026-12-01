## Week 12: Rasters with rasterio
- clip_raster.py - clip the dem by the shapefile
- inspect_raster.py - show raster properties, hight, witdth, crs, res, etc
- ndvi.py - calculate NDVI using landsat red and near infra red bands
- pixel_coords.py - shows pixel coordinates (top left corner of the raster)
- plot_raster.py - makes map of the NDVI
- ndvi_map.png - result ndvi map of the plot_raster.py
- read_values.py - show raster pixel values and stats (with/without nodata)
- reproject_raster.py - reproject raster to other CRS 
- sample_points.py - extract the raster values (dem) by ward points
- zonal_stats.py - raster zonal statistics (summerize the raster values by shapefils)


## Raster operations on the project data

The vast geographic extent of the project area makes accessing images and making radiometric corrections difficult

# Limitation
reproject_raster.py scrit is not working probably due to rastario installion problem, the code is checked and it is correct 