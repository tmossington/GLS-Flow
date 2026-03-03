## Authentication and token management
import requests
from dotenv import load_dotenv
import os
from requests.exceptions import RequestException


load_dotenv()

username = os.getenv("CDSE_USERNAME")
password = os.getenv("CDSE_PASSWORD")

# Function for authenticating with CDSE (Linux/Unix)
def authenticate(username, password):
    auth_url = 'https://identity.dataspace.copernicus.eu/auth/realms/CDSE/protocol/openid-connect/token'
    client_id = 'cdse-public'
    grant_type = 'password'
    
    try:
        response = requests.post(auth_url, data={'username': username, 'password': password, 'client_id': client_id, 'grant_type': grant_type})
        response.raise_for_status()
        
        tokens = response.json()
        
        access_token = tokens["access_token"]
        refresh_token = tokens["refresh_token"]
        return access_token, refresh_token
    except RequestException as e:
        print(f"Unknown error: {e}")
        return
 
