from core.logger import Logger

from collectors.system_snapshot_builder import SystemSnapshotBuilder

from checks.cpu import CpuCheck
from checks.memory import MemoryCheck
from checks.disk import DiskCheck

from checks.temperature import TemperatureCheck

from checks.uptime import UptimeCheck

class Engine:

    def __init__(self):

        self.snapshot_builder = SystemSnapshotBuilder()

        self.checks = [
            CpuCheck(),
            MemoryCheck(),
            DiskCheck(),
            TemperatureCheck(),
            UptimeCheck(),  
        ]

    def run(self):

        results = []

        snapshot = self.snapshot_builder.build()

        for check in self.checks:

            try:

                result = check.run(snapshot)

                if result is not None:
                    results.append(result)

            except Exception as error:

                Logger.error(
                    f"Error ejecutando {check.__class__.__name__}: {error}"
                )

        return results
