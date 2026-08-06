import time
import psutil

from ..models.system_snapshot import SystemSnapshot


class SystemSnapshotBuilder:

    def build(self):

        snapshot = SystemSnapshot()

        snapshot.cpu.usage = psutil.cpu_percent(interval=1)
        snapshot.cpu.cores = psutil.cpu_count()

        memory = psutil.virtual_memory()

        snapshot.memory.percent = memory.percent
        snapshot.memory.used = memory.used
        snapshot.memory.available = memory.available
        snapshot.memory.total = memory.total

        disk = psutil.disk_usage("/")

        snapshot.disk.percent = disk.percent
        snapshot.disk.used = disk.used
        snapshot.disk.free = disk.free
        snapshot.disk.total = disk.total

        snapshot.uptime_days = int(
            (time.time() - psutil.boot_time()) / 86400
        )

        return snapshot