import requests

# try: attempt the request
try:
    response = requests.get(
        "https://thisurldoesnotexist.example.com")

# except: runs ONLY if the request failed
except requests.exceptions.RequestException:
    print("Error: Could not reach the server.")
    print("Check your connection and try again.")
    exit()

# if the server answered, check the status code
if response.status_code != 200:
    print("Error: status code", response.status_code)
else:
    data = response.json()
    print(data)