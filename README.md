# Aplicativo de prueba 2

Servidor web mínimo en Python (solo biblioteca estándar) para probar el flujo de solicitud de despliegue
en AMADSI. Muestra una página de confirmación y cuenta las visitas. No usa base de datos ni variables de
entorno obligatorias.

- Puerto que expone el contenedor: **80**
- Verificación de salud: `/salud` responde `ok`
- Se construye desde este repositorio con el `Dockerfile` (no requiere imagen publicada).

## Datos sugeridos para la solicitud en AMADSI

| Campo | Valor |
|---|---|
| Nombre del aplicativo | Aplicativo de prueba 2 |
| Descripción y propósito | Servidor web en Python para probar el flujo de solicitud de despliegue. |
| Asignatura o proyecto académico | Prueba de usabilidad de AMADSI |
| URL del repositorio | URL pública de este repositorio |
| Imagen de contenedor | (vacío: se construye desde el repositorio) |
| Tecnologías | Docker |
| Otras tecnologías | Python |
| Puerto que expone la aplicación | 80 |
| Variables de entorno | (vacío) |
| Requiere base de datos | No |
| CPU (núcleos) | 0.25 |
| RAM (MB) | 128 |
| Almacenamiento (GB) | 1 |
| Subdominio | uno libre, por ejemplo `pruebasus2` |
| Desplegado hasta | una fecha cercana, por ejemplo 31/12/2026 |

## Probarlo en un equipo con Python, Docker o Podman

```
python app.py                      # local: PORT=8000, abrir http://localhost:8000
docker build -t app-prueba-2 .
docker run --rm -p 8000:80 app-prueba-2
```
