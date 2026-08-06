from core.logger import Logger
from scoring.health_score import HealthScore


class HomeAssistantReport:

    @staticmethod
    def _slug(name):

        return name.strip().lower().replace(" ", "_")

    @staticmethod
    def generate(results, api):

        for result in results:

            entity_id = f"sensor.babex_{HomeAssistantReport._slug(result.name)}"

            attributes = {
                "friendly_name": f"BABEX {result.name}",
                "severity": result.severity.name,
                "message": result.message,
                "metrics": result.metrics,
                "recommendations": [
                    {
                        "title": recommendation.title,
                        "description": recommendation.description
                    }
                    for recommendation in result.recommendations
                ],
                "icon": "mdi:server"
            }

            try:
                api.set_state(entity_id, result.score, attributes)
                Logger.info(f"Publicado {entity_id} -> {result.score}")
            except Exception as error:
                Logger.error(f"Error publicando {entity_id} en Home Assistant: {error}")

        score = HealthScore.calculate(results)

        try:
            api.set_state(
                "sensor.babex_health_score",
                score,
                {
                    "friendly_name": "BABEX Health Score",
                    "unit_of_measurement": "pts",
                    "icon": "mdi:heart-pulse"
                }
            )
            Logger.info(f"Publicado sensor.babex_health_score -> {score}")
        except Exception as error:
            Logger.error(f"Error publicando health score en Home Assistant: {error}")