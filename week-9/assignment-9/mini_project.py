# ===== mini_project.py: COUNTRY EXPLORER =====
import os
import requests

# --- KEY SETUP (same as Warmup 3) ---
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")
if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()
headers = {"Authorization": f"Bearer {API_KEY}"}

# --- FETCH ALL COUNTRIES (once, when the script starts) ---
url = ("https://api.restcountries.com/countries/v5"
       "?response_fields=names.common,capitals,region,population")

# try/except: handle network errors (Warmup 4)
try:
    response = requests.get(url, headers=headers)
except requests.exceptions.RequestException:
    print("Error: Could not reach the server. Check your connection and try again.")
    exit()

# status check: not 200 = stop (Warmup 4)
if response.status_code != 200:
    print("Error: status code", response.status_code)
    exit()

raw_list = response.json()["data"]["objects"]

# --- BUILD A LIST OF DICTIONARIES ---
countries = []
for item in raw_list:
    # capitals is a list, and some countries have none
    capitals = item.get("capitals")
    if capitals:
        capital = capitals[0].get("name", "N/A")
    else:
        capital = "N/A"

    # one clean dictionary per country
    country = {
        "name": item["names"]["common"],
        "capital": capital,
        "region": item.get("region", "N/A"),
        "population": item.get("population", 0),
    }
    countries.append(country)

# helper: tells sort() to sort by population
def get_population(country):
    return country["population"]

# --- MENU LOOP ---
while True:
    print("\n=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")
    choice = input("Choose an option (1-3): ")

    # OPTION 1: search by name (case-insensitive, partial match)
    if choice == "1":
        term = input("Search: ").lower()
        found = False
        for c in countries:
            if term in c["name"].lower():
                print(f"{c['name']} — Capital: {c['capital']} | "
                      f"Region: {c['region']} | "
                      f"Population: {c['population']:,}")
                found = True
        if not found:
            print("No matches found.")

    # OPTION 2: filter by region, largest population first
    elif choice == "2":
        region = input("Region: ").lower()
        matches = []
        for c in countries:
            if c["region"].lower() == region:
                matches.append(c)
        matches.sort(key=get_population, reverse=True)
        if not matches:
            print("No countries found in that region.")
        for c in matches:
            print(f"{c['name']} — Capital: {c['capital']} | "
                  f"Population: {c['population']:,}")

    # OPTION 3: quit
    elif choice == "3":
        print("Goodbye!")
        break

    # anything else
    else:
        print("Please choose 1, 2, or 3.")