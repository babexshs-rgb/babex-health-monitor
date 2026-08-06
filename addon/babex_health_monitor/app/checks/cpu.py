from .base import BaseCheck
from ..models.recommendation import Recommendation

class CpuCheck(BaseCheck):

    NAME = "CPU"

    def run(self, snapshot):

        usage = snapshot.cpu.usage
        cores = snapshot.cpu.cores

        metrics = {
            "usage": usage,
            "cores": cores
        }

        if usage < 70:

            return self.ok(
                score=100,
                message="Uso de CPU normal.",
                metrics=metrics
            )

        if usage < 90:

            return self.warning(
                score=70,
                message="Uso elevado de CPU.",
                metrics=metrics,
                recommendations=[
                    Recommendation(
                        title="Revisar consumo de CPU",
                        description="Comprueba si algún complemento o integración está utilizando demasiados recursos."
                    )
                ]
            )

        return self.critical(
            score=20,
            message="CPU saturada.",
            metrics=metrics,
            recommendations=[
                Recommendation(
                    title="CPU saturada",
                    description="Reinicia el sistema o identifica el proceso que está consumiendo la CPU."
                )
            ]
        )