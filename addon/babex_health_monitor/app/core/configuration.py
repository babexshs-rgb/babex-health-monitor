"""
Configuración global de BABEX Health Monitor
"""

APP_NAME = "BABEX Health Monitor"
VERSION = "0.1.0-alpha"

# Intervalo entre comprobaciones (segundos)
CHECK_INTERVAL = 30

# Umbrales CPU (%)
CPU_OK = 70
CPU_WARNING = 90

# Umbrales Memoria (%)
MEMORY_OK = 75
MEMORY_WARNING = 90

# Umbrales Disco (%)
DISK_OK = 80
DISK_WARNING = 95

# Umbral Temperatura (°C)
TEMP_WARNING = 75
