from core.logger import Logger
from scoring.health_score import HealthScore


class ConsoleReport:

    @staticmethod
    def generate(results):

        Logger.info("--------------------------------")

        for result in results:

            Logger.info(f"[{result.severity.name}] {result.name}")
            Logger.info(f"Mensaje: {result.message}")
            Logger.info(f"Puntuación: {result.score}")

            if result.metrics:

                Logger.info("Métricas:")

                for key, value in result.metrics.items():
                    Logger.info(f"  - {key}: {value}")

            if result.recommendations:

                Logger.info("Recomendaciones:")

                for recommendation in result.recommendations:

                    Logger.info(f"  • {recommendation.title}")
                    Logger.info(f"    {recommendation.description}")

            Logger.info("--------------------------------")

        score = HealthScore.calculate(results)

        Logger.info(f"HEALTH SCORE = {score}/100")
