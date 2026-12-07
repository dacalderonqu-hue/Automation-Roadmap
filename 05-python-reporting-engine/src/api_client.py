import requests
class APIClient:
    def __init__(self, base_url, timeout=10):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        
    def get(self, endpoint):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.Timeout as error:
            raise RuntimeError(f"Request to {url} timed out: {error}")
        except requests.exceptions.ConnectionError as error:
            raise RuntimeError(f"Connection error occurred while requesting {url}: {error}")
        except requests.exceptions.HTTPError as error:
            raise RuntimeError(f"HTTP error occurred while requesting {url}: {error}")
        except requests.exceptions.JSONDecodeError as error:
            raise RuntimeError(f"Failed to decode JSON response from {url}: {error}")
        