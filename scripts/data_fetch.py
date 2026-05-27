import requests
import pandas as pd
import time

ZONES ={
    "Gachibowli": (17.4401, 78.3489),
    "Kukatpally": (17.4875, 78.3953),
    "Ameerpet": (17.4375, 78.4482),
    "Charminar": (17.3616, 78.4747),
    "Secunderabad": (17.4399, 78.4983),
    "LB_Nagar": (17.3457, 78.5522),
    "Banjara_Hills": (17.4175, 78.4433),
    "Hitec_City": (17.4483, 78.3915),
    "Uppal": (17.3984, 78.5583),
    "Mehdipatnam": (17.3917, 78.4411),
    "Miyapur": (17.4948, 78.3500),
    "Dilsukhnagar": (17.3688, 78.5247)
}
SERVERS = {
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://lz4.overpass-api.de/api/interpreter"
}
CATEGORIES = {
    "hospital" : 'node["amenity" = "hospital"]',
    "pharmacy" : 'node["amenity" = "pharmacy"]',
    "petrol" : 'node["amenity" = "fuel"]'
}

def fetch_osm_data(zone_name, lat, lon):
    all_results = []
    
    # Custom Header to tell the server who we are
    headers = {
        'User-Agent': 'GeoGapProject_Hyderabad_Student_Research_v1.0',
        'From': 'your_email@example.com' # Optional: helps if they need to contact you instead of blocking
    }

    for cat_name, osm_tag in CATEGORIES.items():
        # Try different servers if one gives an error
        success = False
        for server_url in SERVERS:
            if success: break
            
            print(f"Fetching {cat_name} for {zone_name} using {server_url}...")
            
            query = f"""
            [out:json][timeout:30];
            {osm_tag}(around:3000, {lat}, {lon});
            out body;
            """
            
            try:
                response = requests.get(server_url, params={'data': query}, headers=headers, timeout=40)
                
                if response.status_code == 200:
                    data = response.json()
                    elements = data.get('elements', [])
                    print(f"✅ Found {len(elements)} results.")
                    
                    for element in elements:
                        all_results.append({
                            'zone': zone_name,
                            'category': cat_name,
                            'name': element.get('tags', {}).get('name', 'Unnamed'),
                            'lat': element.get('lat'),
                            'lon': element.get('lon')
                        })
                    success = True
                    # IMPORTANT: Sleep longer between successful calls
                    time.sleep(5) 
                
                elif response.status_code == 429:
                    print("⚠️ Rate limited (429). Switching server...")
                    time.sleep(10) # Heavy sleep if rate limited
                    
            except Exception as e:
                print(f"❌ Server {server_url} failed: {e}")
                continue
                
    return all_results

final_data = []

for zone,coords in ZONES.items():
    zone_data = fetch_osm_data(zone,coords[0],coords[1])
    final_data.extend(zone_data)


df = pd.DataFrame(final_data)

df.to_csv('hyd_geo_data.csv',index = False)

print("Success! Data savaed to hyd_geo_data.csv")



