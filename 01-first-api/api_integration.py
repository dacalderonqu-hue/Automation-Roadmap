# Import the requests library to make HTTP requests
import requests

# This code snippet demonstrates how to make a GET request to an API endpoint and handle the response. It retrieves user information from the JSONPlaceholder API and prints the customer's name, email, and company name if the request is successful. If the request fails, it prints the error status code.
url = "https://jsonplaceholder.typicode.com/users/1"

try:
    response = requests.get(url, timeout=15)  # Set a timeout of 15 seconds for the request
    response.raise_for_status()  # Raise an exception for HTTP errors
    customer = response.json()  # Parse the JSON response

    print("Name: ", customer.get("name"))
    print("Email: ", customer.get("email"))
    print("Company: ", customer.get("company", {}).get("name"))
except requests.exceptions.ConnectionError:
    print("Could not connect to the API.")
except requests.exceptions.Timeout:
    print("The request timed out.")
except requests.exceptions.HTTPError as error:
    print("HTTP error occurred:", error)
except ValueError:
    print("Error parsing JSON response.")
