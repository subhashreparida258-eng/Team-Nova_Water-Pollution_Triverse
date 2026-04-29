import requests
import os

def fetch_metadata(lat, lon):
    API_KEY = os.getenv("PLANET_API_KEY")   # keep your key in env variable

    url = "https://api.planet.com/data/v1/quick-search"

    query = {
        "item_types": ["PSScene"],
        "filter": {
            "type": "GeometryFilter",
            "field_name": "geometry",
            "config": {
                "type": "Point",
                "coordinates": [lon, lat]
            }
        }
    }

    # Correct authentication format
    res = requests.post(
        url,
        auth=(API_KEY, ""),   # username = API key, password blank
        json=query
    )

    # Show error if request fails
    res.raise_for_status()

    return res.json()