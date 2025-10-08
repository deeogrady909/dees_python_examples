import requests, sys

api_url =  "http://127.0.0.1:5000/countries"

print("Getting the all of the countries")
response = requests.get(api_url)

country_list = response.json()

MAX_REC = 20

num_countries=len(country_list)


new_rec = {"id": "X", "name": "NI", "capital": "Belfast", "area": 132}

if num_countries >= MAX_REC:
    print("already have more than enough countries")
    sys.exit(0)

while num_countries < MAX_REC:
    print("Currently we have ", num_countries)
    print("But we want to have 20 records, so adding one here")
    new_rec["id"] = num_countries
    response = requests.post(api_url, json=new_rec)
    num_countries += 1
