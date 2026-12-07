
# tool to talk to websites
import requests


# ask the website for data about the name "michael"
response = requests.get("https://api.agify.io/?name=michael")

# turn the reply into a dictionary
data = response.json()

# get the value of the key "name"
print("Name:", data["name"])

# get the value of the key "age"
print("Predicted age:", data["age"])

# "birthday" is not in the data
# .get() prints the fallback instead of crashing

print("Birthday:", data.get("birthday", "Not available"))
