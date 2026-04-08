## Authentication and token management
import requests
from dotenv import load_dotenv
import os
from requests.exceptions import RequestException




# Function for authenticating with CDSE (Linux/Unix)
def authenticate():
    
    # Get username and password from .env
    load_dotenv()
    username = os.getenv("CDSE_USERNAME")
    password = os.getenv("CDSE_PASSWORD")
    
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
        raise RuntimeError(f"Authentication failed: {e}")

 

