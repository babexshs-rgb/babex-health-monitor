#!/bin/bash

echo "========================================"
echo "BABEX Health Monitor"
echo "Iniciando complemento..."
echo "========================================"

python3 /app/main.py
EXIT_CODE=$?

if [ "$EXIT_CODE" -eq 0 ]; then
    echo "Aplicación finalizada correctamente."
else
    echo "La aplicación terminó con el código ${EXIT_CODE}" >&2
fi

exit $EXIT_CODE