from .base import BaseCheck
from ..models.recommendation import Recommendation


class TemperatureCheck(BaseCheck):

    NAME = "Temperature"

    def run(self, snapshot):

        temperature = snapshot.temperature

        metrics = {
            "temperature": temperature
        }

        if temperature < 60:

            return self.ok(
                score=100,
                message=f"Temperatura correcta ({temperature:.1f}°C).",
                metrics=metrics
            )

        if temperature < 75:

            return self.warning(
                score=70,
                message=f"Temperatura elevada ({temperature:.1f}°C).",
                metrics=metrics,
                recommendations=[
                    Recommendation(
                        title="Mejorar ventilación",
                        description="Comprueba que el equipo tenga una ventilación adecuada."
                    )
                ]
            )

        return self.critical(
            score=20,
            message=f"Temperatura crítica ({temperature:.1f}°C).",
            metrics=metrics,
            recommendations=[
                Recommendation(
                    title="Reducir temperatura",
                    description="Revisa la refrigeración del equipo para evitar sobrecalentamiento."
                )
            ]
        )