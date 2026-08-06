#!/usr/bin/with-contenv bashio

bashio::log.info "========================================"
bashio::log.info "BABEX Health Monitor"
bashio::log.info "Iniciando complemento..."
bashio::log.info "========================================"

python3 /app/main.py

EXIT_CODE=$?

if [ "$EXIT_CODE" -eq 0 ]; then
    bashio::log.info "Aplicación finalizada correctamente."
else
    bashio::log.error "La aplicación terminó con el código ${EXIT_CODE}"
fi

exit $EXIT_CODE