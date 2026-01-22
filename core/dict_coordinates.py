import requests

def add_coordinates_to_disaster_info(disaster_info):
    NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
    
    headers = {
        "User-Agent": "Revive/2.0 (Shakitiyan)"  
    }
    
    location_name = disaster_info.get("location", "")
    
    if not location_name:
        print("Location field is empty.")
        disaster_info["coordinates"] = None
        return disaster_info
    
    params = {
        "q": location_name,
        "format": "json",
        "addressdetails": 1,
        "limit": 1,
    }
    
    try:
        response = requests.get(NOMINATIM_URL, params=params, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        if data:
            lat = float(data[0]["lat"])
            lon = float(data[0]["lon"])
            disaster_info["coordinates"] = {"lat": lat, "lng": lon}
        else:
            print(f"Location '{location_name}' not found.")
            disaster_info["coordinates"] = None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching coordinates for '{location_name}' using Nominatim: {e}")
        disaster_info["coordinates"] = None

    return disaster_info
