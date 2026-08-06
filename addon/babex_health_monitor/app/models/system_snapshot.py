from dataclasses import dataclass, field

from .cpu_info import CpuInfo
from .memory_info import MemoryInfo
from .disk_info import DiskInfo


@dataclass
class SystemSnapshot:

    cpu: CpuInfo = field(default_factory=CpuInfo)

    memory: MemoryInfo = field(default_factory=MemoryInfo)

    disk: DiskInfo = field(default_factory=DiskInfo)

    uptime_days: int = 0

    temperature: float = 0.0
