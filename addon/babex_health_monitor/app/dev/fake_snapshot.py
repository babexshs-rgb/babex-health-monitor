from ..models.system_snapshot import SystemSnapshot


class FakeSnapshot:

    @staticmethod
    def healthy():

        snapshot = SystemSnapshot()

        snapshot.cpu.usage = 22
        snapshot.cpu.cores = 4

        snapshot.memory.percent = 41
        snapshot.memory.used = 1700000000
        snapshot.memory.available = 2300000000
        snapshot.memory.total = 4000000000

        snapshot.disk.percent = 53
        snapshot.disk.used = 64000000000
        snapshot.disk.free = 56000000000
        snapshot.disk.total = 120000000000

        snapshot.temperature = 42

        snapshot.uptime_days = 45

        return snapshot

    @staticmethod
    def critical():

        snapshot = SystemSnapshot()

        snapshot.cpu.usage = 98
        snapshot.cpu.cores = 4

        snapshot.memory.percent = 95
        snapshot.memory.used = 3900000000
        snapshot.memory.available = 100000000
        snapshot.memory.total = 4000000000

        snapshot.disk.percent = 99
        snapshot.disk.used = 119000000000
        snapshot.disk.free = 1000000000
        snapshot.disk.total = 120000000000

        snapshot.temperature = 82

        snapshot.uptime_days = 0

        return snapshot