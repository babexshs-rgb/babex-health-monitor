from dataclasses import dataclass


@dataclass
class DiskInfo:

    percent: float = 0.0

    used: int = 0

    free: int = 0

    total: int = 0
