import requests

def get_area_from_osm(location):
    """
    Fetch the land area of a location from OpenStreetMap's Nominatim API using bounding box data.
    """
    url = f"https://nominatim.openstreetmap.org/search?q={location}&format=json&addressdetails=1&polygon_geojson=1"
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    
    if response.status_code == 200:
        data = response.json()
        if data:
            # Extracting the bounding box or geojson area data
            bbox = data[0].get('boundingbox')
            if bbox:
                # Calculate the approximate area of the bounding box (in km²)
                lat1, lat2, lon1, lon2 = map(float, bbox)
                # Approximate calculation of area: area = width * height
                width = (lon2 - lon1) * 40008 / 360  # Longitude difference in km (approximation)
                height = (lat2 - lat1) * 111  # Latitude difference in km
                area = width * height
                print(f"Bounding Box for {location}: {lat1}, {lat2}, {lon1}, {lon2}")
                return area
            else:
                print(f"No bounding box data for {location} from OSM.")
    return 0  # Return 0 if no area is found

def append_total_area(data_dict):
    """
    Takes a dictionary with a 'location' key and appends the total land area calculated from OSM.
    """
    locations = data_dict['location'].split(', ')
    total_area = 0
    
    for location in locations:
        # Fetch land area from OSM
        area = get_area_from_osm(location)
        
        if area == 0:
            print(f"Land area not found for {location} using OSM.")
        else:
            print(f"Land area for {location}: {area} km²")
        
        total_area += area
    
    # Append the total land area to the dictionary
    data_dict['land_area'] = total_area
    return data_dict

# Example Usage
data_dict = {
    'location': 'Kerala, Karnataka, Andhra Pradesh, Tamil Nadu',
    'disaster_type': 'Heavy rain',
    'news_source': 'Weather Channel',
    'data': 'Heavy rains expected over the weekend.',
    'severity': 'medium'
}

result = append_total_area(data_dict)
print(result)
