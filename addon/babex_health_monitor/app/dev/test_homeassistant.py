from integrations.homeassistant_api import HomeAssistantAPI


URL = "http://localhost:8123"

TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiI2NWYwNDZmMzdmMGU0ODE2OTEyNmI5NDYwN2JjNDVkNiIsImlhdCI6MTc4NjAyOTgxNCwiZXhwIjoyMTAxMzg5ODE0fQ.v5sQ40fTvjmkKDv8e6uRSTYriUdXyDOSFALYK-Sc3zw"


api = HomeAssistantAPI(URL, TOKEN)

config = api.get_config()

print()

print("Home Assistant")

print("----------------------")

for key, value in config.items():

    print(f"{key}: {value}")
