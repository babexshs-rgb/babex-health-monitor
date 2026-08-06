from dataclasses import dataclass


@dataclass
class MemoryInfo:

    percent: float = 0.0

    used: int = 0

    available: int = 0

    total: int = 0
