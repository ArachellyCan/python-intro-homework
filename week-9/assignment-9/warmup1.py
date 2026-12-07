# tool to talk to websites
import requests

# ask the website for data about the name "micheal"
response =requests.get("https://api.agify.io/?name=micheal")

# 200 = it worked
print("Status code:", response.status_code)

# turn the reply into a dictionary
data = response.json()

# show the whole dictionary (count, name, age)
print("Response:",data)
