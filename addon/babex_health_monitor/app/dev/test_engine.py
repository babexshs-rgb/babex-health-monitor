from ..checks.cpu import CpuCheck
from ..checks.memory import MemoryCheck
from ..checks.disk import DiskCheck
from ..checks.temperature import TemperatureCheck
from ..checks.uptime import UptimeCheck

from .fake_snapshot import FakeSnapshot


def run(snapshot):

    checks = [
        CpuCheck(),
        MemoryCheck(),
        DiskCheck(),
        TemperatureCheck(),
        UptimeCheck(),
    ]

    print()
    print("===================================")
    print(" BABEX HEALTH MONITOR - DEV TEST")
    print("===================================")
    print()

    for check in checks:

        result = check.run(snapshot)

        print(f"[{result.severity.name}] {result.name}")
        print(f"Score: {result.score}")
        print(f"Message: {result.message}")

        if result.metrics:

            print("Metrics:")

            for key, value in result.metrics.items():
                print(f"  {key}: {value}")

        if result.recommendations:

            print("Recommendations:")

            for recommendation in result.recommendations:

                print(f"  - {recommendation.title}")
                print(f"    {recommendation.description}")

        print()


if __name__ == "__main__":

    print("========== HEALTHY ==========")

    run(FakeSnapshot.healthy())

    print()

    print("========== CRITICAL ==========")

    run(FakeSnapshot.critical())