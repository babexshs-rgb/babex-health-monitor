import os

from core.configuration import APP_NAME, VERSION
from core.logger import Logger
from core.engine import Engine
from reports.console_report import ConsoleReport
from reports.homeassistant_report import HomeAssistantReport
from integrations.homeassistant_api import HomeAssistantAPI


def get_ha_api():

    supervisor_token = os.environ.get("SUPERVISOR_TOKEN")

    if supervisor_token:
        return HomeAssistantAPI("http://supervisor/core", supervisor_token)

    dev_token = os.environ.get("HA_TOKEN")

    if dev_token:
        dev_url = os.environ.get("HA_URL", "http://localhost:8123")
        return HomeAssistantAPI(dev_url, dev_token)

    return None


def main():

    Logger.info(f"{APP_NAME} {VERSION}")
    Logger.info("Iniciando motor de diagnóstico...")

    try:
        engine = Engine()
        results = engine.run()

        if not results:
            Logger.warning("No se ha obtenido ningún resultado.")
            return

        ConsoleReport.generate(results)

        api = get_ha_api()

        if api:
            HomeAssistantReport.generate(results, api)
        else:
            Logger.warning("Sin conexión a Home Assistant configurada: no se publican sensores.")

    except Exception as error:
        Logger.error(f"Error inesperado: {error}")


if __name__ == "__main__":
    main()