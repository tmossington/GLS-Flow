from auth import authenticate
from catalog import query_catalogue

access_token, refresh_token = authenticate()

area_of_interest = [56.0, 57.5, 25.5, 27.0]

date_range = ["2026-01-01T00:00:00.000Z", "2026-02-27T00:00:00.000Z"]

satellite_type = "SENTINEL-1"

product = "GRDH"

results = (query_catalogue(access_token=access_token, area_of_interest=area_of_interest, date_range=date_range, satellite_type=satellite_type, processing_level=product))

print(len(results))
