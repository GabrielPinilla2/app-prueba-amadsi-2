"""Aplicativo de prueba 2: servidor web mínimo en Python, sin dependencias externas.

Muestra una página de confirmación y cuenta las visitas desde que arrancó el contenedor.
"""
import html
import os
import socket
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Lock

PUERTO = int(os.environ.get("PORT", "8000"))
INICIO = datetime.now()
visitas = 0
candado = Lock()

PAGINA = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Aplicativo de prueba 2 · Ingeniería de Sistemas UFPS</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; font-family: "Segoe UI", Arial, sans-serif; background: #eef2f6; color: #262626;
           min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 24px; }}
    .tarjeta {{ background: #fff; max-width: 560px; width: 100%; border-radius: 10px; overflow: hidden;
               box-shadow: 0 4px 18px rgba(0,0,0,.08); }}
    .cabecera {{ background: #1f3b63; color: #fff; padding: 20px 28px; font-size: 20px; font-weight: 600; }}
    .cuerpo {{ padding: 24px 28px; line-height: 1.5; }}
    .ok {{ display: inline-block; background: #e7f5ec; color: #1e7b45; border-radius: 20px; padding: 4px 14px;
          font-weight: 600; margin-bottom: 12px; }}
    dl {{ display: grid; grid-template-columns: max-content 1fr; gap: 6px 16px; margin: 18px 0 0; }}
    dt {{ color: #6b6b6b; }}
    dd {{ margin: 0; word-break: break-all; }}
    .pie {{ padding: 14px 28px; background: #f7f7f8; color: #8a8a8a; font-size: 13px; }}
  </style>
</head>
<body>
  <main class="tarjeta">
    <div class="cabecera">Aplicativo de prueba 2</div>
    <div class="cuerpo">
      <span class="ok">&#10003; Despliegue funcionando</span>
      <p>Si ve esta página, el aplicativo en Python se desplegó correctamente en el servidor del
         Departamento de Sistemas e Informática y su subdominio está publicado.</p>
      <dl>
        <dt>Dirección</dt><dd>{direccion}</dd>
        <dt>Contenedor</dt><dd>{contenedor}</dd>
        <dt>En ejecución desde</dt><dd>{inicio}</dd>
        <dt>Visitas</dt><dd>{visitas}</dd>
      </dl>
    </div>
    <div class="pie">Programa de Ingeniería de Sistemas · UFPS · Aplicativo usado solo para pruebas.</div>
  </main>
</body>
</html>
"""


class Manejador(BaseHTTPRequestHandler):
    def _responder(self, codigo, tipo, cuerpo):
        datos = cuerpo.encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", f"{tipo}; charset=utf-8")
        self.send_header("Content-Length", str(len(datos)))
        self.end_headers()
        self.wfile.write(datos)

    def do_GET(self):
        global visitas
        if self.path == "/salud":
            self._responder(200, "text/plain", "ok\n")
            return
        if self.path not in ("/", "/index.html"):
            self._responder(404, "text/plain", "No encontrado\n")
            return
        with candado:
            visitas += 1
            total = visitas
        self._responder(200, "text/html", PAGINA.format(
            direccion=html.escape(self.headers.get("Host", "")),
            contenedor=html.escape(socket.gethostname()),
            inicio=INICIO.strftime("%Y-%m-%d %H:%M"),
            visitas=total,
        ))

    def log_message(self, formato, *args):
        print("%s - %s" % (self.address_string(), formato % args), flush=True)


if __name__ == "__main__":
    print(f"Escuchando en el puerto {PUERTO}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PUERTO), Manejador).serve_forever()
