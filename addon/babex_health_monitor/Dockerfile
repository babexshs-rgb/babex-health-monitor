ARG BUILD_FROM
FROM ${BUILD_FROM}

# Dependencias del sistema
RUN apk add --no-cache \
    python3 \
    py3-psutil \
    py3-requests

# Código de la aplicación
COPY app /app
COPY run.sh /run.sh

# Normaliza saltos de línea (Windows guarda CRLF, Linux necesita LF)
RUN sed -i 's/\r$//' /run.sh && chmod +x /run.sh

WORKDIR /app

ENTRYPOINT ["/run.sh"]