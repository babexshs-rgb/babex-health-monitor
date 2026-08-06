from .base import BaseCheck
from ..models.recommendation import Recommendation

class DiskCheck(BaseCheck):

    NAME = "Disk"

    def run(self, snapshot):

        disk = snapshot.disk

        metrics = {
            "percent": disk.percent,
            "used": disk.used,
            "free": disk.free,
            "total": disk.total
        }

        if disk.percent < 80:

            return self.ok(
                score=100,
                message="Espacio en disco correcto.",
                metrics=metrics
            )

        if disk.percent < 95:

            return self.warning(
                score=70,
                message="Queda poco espacio en disco.",
                metrics=metrics,
                recommendations=[
                    Recommendation(
                        title="Liberar espacio",
                        description="Revisa la base de datos, los backups y los registros para liberar almacenamiento."
                    )
                ]
            )

        return self.critical(
            score=10,
            message="Disco prácticamente lleno.",
            metrics=metrics,
            recommendations=[
                Recommendation(
                    title="Disco crítico",
                    description="Libera espacio inmediatamente para evitar fallos en Home Assistant."
                )
            ]
        )