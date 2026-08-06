import requests


class HomeAssistantAPI:

    def __init__(self, url, token):

        self.url = url.rstrip("/")

        self.headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }

    def get_config(self):

        response = requests.get(
            f"{self.url}/api/config",
            headers=self.headers,
            timeout=10
        )

        response.raise_for_status()

        return response.json()
