# Francisco Villa                   12/04/2026
# Advanced Python                   Module 9.2
# This program works with API

import requests
import json

# create a formatted string of the Python JSON object
def jprint(obj):  
    text = json.dumps(obj, sort_keys=True, indent=4) 
    print(text) 


response = requests.get('https://futuramaapi.com/api/characters')
jprint(response.json())