from .base import BaseCheck
from ..models.recommendation import Recommendation

class MemoryCheck(BaseCheck):

    NAME = "Memory"

    def run(self, snapshot):

        memory = snapshot.memory

        metrics = {
            "percent": memory.percent,
            "used": memory.used,
            "available": memory.available,
            "total": memory.total
        }

        if memory.percent < 75:

            return self.ok(
                score=100,
                message="Uso de memoria normal.",
                metrics=metrics
            )

        if memory.percent < 90:

            return self.warning(
                score=70,
                message="Uso elevado de memoria.",
                metrics=metrics,
                recommendations=[
                    Recommendation(
                        title="Revisar consumo de memoria",
                        description="Comprueba si algún complemento está utilizando demasiada memoria RAM."
                    )
                ]
            )

        return self.critical(
            score=20,
            message="Memoria prácticamente agotada.",
            metrics=metrics,
            recommendations=[
                Recommendation(
                    title="Memoria crítica",
                    description="Reinicia Home Assistant o revisa los complementos con mayor consumo."
                )
            ]
        )