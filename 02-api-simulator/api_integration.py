
import requests

url = "https://jsonplaceholder.typicode.com/posts"

customer = {
    "name": "Michael Scott",
    "email": "michael.scott@example.com",
    "property_type": "Apartment",
    "budget": 150000
}

try:
    response = requests.post(
        url,
        json=customer,
        timeout=15
    )

    response.raise_for_status()

    result = response.json()

    print(response.status_code, ": Customer data submitted successfully!")
    print("Created record ID:", result.get("id"))
    print("Response:", result)

except requests.exceptions.Timeout:
    print("Request timed out. Please try again later.")

except requests.exceptions.HTTPError as http_err:
    print("HTTP error occurred:", http_err)

except requests.exceptions.ConnectionError:
    print("Could not connect to the API.")

except ValueError as err:
    print("JSON decoding failed:", err)

except requests.exceptions.RequestException as err:
    print("Request failed:", err)
