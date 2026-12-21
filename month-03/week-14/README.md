## Week 14: Build week, my analysis pipeline
- ward_tools.py - collections of functions for vector and raster data preparation and processing that can be imported and used the functions in another code

- pipline.py - script setting the input layers, output diectory, CRS and constants. It colles the functions in ward_tools.py in orderly manner and impliment the analysis by using if __name__ =="__main__": main() at the end.

- output folder - storing table, geopackage, map and log files after running pipline.py based on the exercise data

- my_pipeline.py - pipeline.py adjusted based on my project data; functions in ward_tools.py are included to handle the data analysis; such as load_points_from_my_csv and zonal_sum

- myoutput folder - results of the my_pipeline.py (table, geopackage, map and log files)
