import json
import requests

API_KEY = "123"

club = input("Enter Football Club Name: ")

url = f"https://www.thesportsdb.com/api/v1/json/{API_KEY}/searchteams.php?t={club}"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    if data['teams']:
        print(json.dumps(data, indent=4))
    else:
        print("No football club found!")

else:
    print("Error:", response.status_code)