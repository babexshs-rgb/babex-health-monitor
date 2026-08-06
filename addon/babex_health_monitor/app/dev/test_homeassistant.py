from integrations.homeassistant_api import HomeAssistantAPI


URL = "http://homeassistant.local:8123"

TOKEN = "PEGA_AQUI_UN_LONG_LIVED_ACCESS_TOKEN"


api = HomeAssistantAPI(URL, TOKEN)

config = api.get_config()

print()

print("Home Assistant")

print("----------------------")

for key, value in config.items():

    print(f"{key}: {value}")