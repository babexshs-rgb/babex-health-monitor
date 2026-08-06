from core.configuration import APP_NAME, VERSION
from core.logger import Logger
from core.engine import Engine
from reports.console_report import ConsoleReport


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

    except Exception as error:

        Logger.error(f"Error inesperado: {error}")


if __name__ == "__main__":
    main()
