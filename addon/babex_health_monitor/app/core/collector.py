import platform
import socket
from datetime import datetime


class Collector:

    def collect_system_info(self):

        return {
            "hostname": socket.gethostname(),
            "system": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "python": platform.python_version(),
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
