import requests

api_url =  "http://127.0.0.1:5000/countries"

response = requests.get(api_url)

country_list = response.json()

#print(response.json())


for country_dict in country_list:
    for key, value in country_dict.items():
        #print(key, value)
        if key == "id" and value == 1:
            print(key, value)
            print(country_dict)
    #print()
