

# tool to read my computer's settings
import os

# tool to talk to websites
import requests


# look for my key saved in the terminal
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

# if no key was found...
if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

#ID card" sent with the request
headers = {"Authorization": f"Bearer {API_KEY}"}    

# the web address (split in 3 lines)
url = ("https://api.restcountries.com/"
       "countries/v5/region/Europe"
       "?response_fields=names.common,population")

# ask the website for data, send the key
response = requests.get(url, headers=headers)

# 200 = it worked, 401 = key problem
print("Status code:", response.status_code)

# reply -> Python data
data = response.json()

# the list of countries is in here
countries = data["data"]["objects"]

# go through the first 10 countries
for item in countries[:10]:
    # print the common name (names -> common)
    print(item["names"]["common"]) 