from .base import BaseCheck
from ..models.recommendation import Recommendation


class UptimeCheck(BaseCheck):

    NAME = "Uptime"

    def run(self, snapshot):

        days = snapshot.uptime_days

        uptime = f"{days}d"

        metrics = {
            "uptime": uptime,
            "days": days
        }

        if days >= 7:

            return self.ok(
                score=100,
                message=f"Servidor estable ({uptime}).",
                metrics=metrics
            )

        if days >= 1:

            return self.warning(
                score=70,
                message=f"Servidor reiniciado recientemente ({uptime}).",
                metrics=metrics,
                recommendations=[
                    Recommendation(
                        title="Comprobar reinicios",
                        description="Verifica si el reinicio fue debido a una actualización programada."
                    )
                ]
            )

        return self.critical(
            score=20,
            message=f"Servidor iniciado hace poco ({uptime}).",
            metrics=metrics,
            recommendations=[
                Recommendation(
                    title="Revisar estabilidad",
                    description="Si el servidor se reinicia frecuentemente puede existir un problema de alimentación o hardware."
                )
            ]
        )