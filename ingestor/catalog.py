## STAC search

import requests

## Specifiy three things
# 1. Area of interest
# 2. Date range
# 3. product type (Sentinel-1)

#   - Longitude: 56.0° to 57.5° E                                                    
#   - Latitude: 25.5° to 27.0° N 

# access_token: string, area_of_interest: list of 4 floats (lon_min, lon_max, lat_min, lat_max), date_range: list of 2 dates, satellite_type: string
def query_catalogue(access_token, area_of_interest, date_range, satellite_type):
    
    url = 'https://catalogue.dataspace.copernicus.eu/odata/v1/Products'
    return
