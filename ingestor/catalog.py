## STAC search

import requests
from requests.exceptions import RequestException

## Specifiy three things
# 1. Area of interest
# 2. Date range
# 3. product type (Sentinel-1)

#   - Longitude: 56.0° to 57.5° E                                                    
#   - Latitude: 25.5° to 27.0° N 

# access_token: string, area_of_interest: list of 4 floats (lon_min, lon_max, lat_min, lat_max), date_range: list of 2 dates, satellite_type: string
def query_catalogue(access_token, area_of_interest, date_range, satellite_type, processing_level):
    collection_name = f"Collection/Name eq '{satellite_type}'"
    date_filter = f"ContentDate/Start gt {date_range[0]} and ContentDate/Start lt {date_range[1]}"
    
    # break up area of interest into coordinates
    lon_min, lon_max, lat_min, lat_max = area_of_interest
    polygon = (
        f"{lon_min} {lat_min}, "
        f"{lon_max} {lat_min}, "
        f"{lon_max} {lat_max}, "
        f"{lon_min} {lat_max}, "
        f"{lon_min} {lat_min}"
    )
    # construct bbox_filter string
    bbox_filter = f"OData.CSC.Intersects(area=geography'SRID=4326;POLYGON(({polygon}))')"
    
    product_filter = f"contains(Name, '{processing_level}')"
        
    # construct full filter_string with all params
    filter_string = f"{collection_name} and {date_filter} and {bbox_filter} and {product_filter}"
    
    
    url = 'https://catalogue.dataspace.copernicus.eu/odata/v1/Products'
    headers = {"Authorization": f"Bearer {access_token}"}
    
    try:
        response = requests.get(url, headers=headers, params={"$filter": filter_string})
        
        result = response.json()
        
        # list to store all pages of results
        concat_results = list()
        concat_results.extend(result['value'])
        # loop through all pages of results
        while '@odata.nextLink' in result:
            response = requests.get(result['@odata.nextLink'], headers=headers)
            result = response.json()
            concat_results.extend(result['value'])
            
        return concat_results
    except RequestException as e:
        raise RuntimeError(f"Error: {e}")
