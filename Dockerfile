# Aplicativo de prueba 2: servidor web en Python, sin dependencias externas.
# Se usa el nombre completo de la imagen para que funcione igual con Docker y con Podman.
FROM docker.io/library/python:3.12-alpine

WORKDIR /app
COPY app.py .

# Escucha en el puerto 80, el declarado en la solicitud.
ENV PYTHONUNBUFFERED=1 PORT=80
EXPOSE 80
CMD ["python", "app.py"]
