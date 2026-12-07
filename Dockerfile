# Aplicativo de prueba 2: servidor web en Python, sin dependencias externas.
# Se usa el nombre completo de la imagen para que funcione igual con Docker y con Podman.
FROM docker.io/library/python:3.12-alpine

WORKDIR /app
COPY app.py .

# Se ejecuta con un usuario sin privilegios.
RUN adduser -D -H appuser
USER appuser

ENV PYTHONUNBUFFERED=1 PORT=8000
EXPOSE 8000
CMD ["python", "app.py"]
