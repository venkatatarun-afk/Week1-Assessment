
import csv
import json
import requests
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

API_KEY = os.getenv("API_KEY")

print("API Key loaded:", API_KEY is not None)


# --------------------------------
# 1. Read employees.csv
# --------------------------------

employees = []

with open("employees.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

print("Rows read:", len(employees))


# --------------------------------
# 2. Write employees.json
# --------------------------------

with open("employees.json", "w") as file:
    json.dump(employees, file, indent=4)


# --------------------------------
# 3. Write high_earners.csv
# --------------------------------

high_earners = [
    emp for emp in employees
    if emp["salary"] > 50000
]

with open("high_earners.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=employees[0].keys()
    )

    writer.writeheader()
    writer.writerows(high_earners)

print("High earners:", len(high_earners))


# --------------------------------
# 4. GET API users
# --------------------------------

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    users = response.json()

    for user in users[:3]:
        print(
            user.get("id"),
            "-",
            user.get("name"),
            "-",
            user.get("email")
        )

    # Parse nested JSON using get()
    user_details = []

    for user in users:
        company = user.get("company", {})

        user_details.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "company_name": company.get("name"),
            "catch_phrase": company.get("catchPhrase")
        })

    # Save nested JSON data
    with open("users.json", "w") as file:
        json.dump(user_details, file, indent=4)

except requests.exceptions.Timeout:
    print("Request timed out!")

except requests.exceptions.ConnectionError:
    print("Connection error!")

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)


# --------------------------------
# 5. Handle 404 error
# --------------------------------

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        response.raise_for_status()
        print(response.json())

except requests.exceptions.Timeout:
    print("Request timed out!")

except requests.exceptions.ConnectionError:
    print("Connection error!")

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)
