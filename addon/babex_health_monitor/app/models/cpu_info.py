from dataclasses import dataclass


@dataclass
class CpuInfo:

    usage: float = 0.0

    cores: int = 0
