import re

import requests
import json
import os
# 1. Define the API endpoint
API_URL = "https://jsonplaceholder.typicode.com/users"
LANDING_ZONE = "raw_data/raw_users.json"
def extract_data():
    print(f"📡 Sending GET request to{API_URL}...")
    # 2. Make the HTTP GET request
    response = requests.get(API_URL)
    # 3. Check if the request was successful (Status Code 200)
    if response.status_code == 200:
        print("✅ Data successfully retrieved!")
        data = response.json() # Parse the response to a Python dictionary
        # 4. Save the raw JSON data to our local landing zone
        with open(LANDING_ZONE, "w") as file:
            json.dump(data, file, indent=4)
        print(f"💾 Raw data saved to{LANDING_ZONE}")
    else:
        print(f"❌ Failed to retrieve data. Status code:{response.status_code}")
    
if __name__ == "__main__":
    extract_data()