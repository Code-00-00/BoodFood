"""
Router que provee una UI simple y un endpoint para ejecutar pruebas automáticas (smoke tests)
sobre los endpoints de FastAPI expuestos en /api/v1/. La UI llama al endpoint /debug/run
que hace peticiones HTTP locales y devuelve un resumen JSON con resultados.
"""
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.testclient import TestClient
import time

# Import create_fastapi_app lazily inside the runner to avoid circular imports

router = APIRouter()

# Lista de endpoints a probar (método, path relativa a /api)
ENDPOINTS = [
    ("GET", "/api/v1/mesas"),
    ("GET", "/api/v1/menu"),
    ("GET", "/api/v1/categorias"),
    ("GET", "/api/v1/servicios"),
    ("GET", "/api/v1/inventario"),
    ("GET", "/api/v1/inventario-movimientos"),
    ("GET", "/api/v1/recetas"),
    ("GET", "/api/v1/pedidos"),
    ("GET", "/api/v1/usuarios"),
    ("GET", "/api/v1/meseros"),
    ("GET", "/api/v1/piscina/productos"),
    ("GET", "/api/v1/piscina/servicios"),
]


@router.get("/debug/ui", response_class=HTMLResponse)
async def debug_ui(request: Request):
    html = """
    <html>
      <head>
        <meta charset="utf-8">
        <title>FastAPI Debug Tests</title>
        <style>
          body{font-family:Arial;margin:20px}
          button{padding:10px 16px;font-size:14px}
          pre{background:#f4f4f4;padding:12px;border-radius:6px}
        </style>
      </head>
      <body>
        <h2>FastAPI - Test Runner</h2>
        <p>Ejecuta pruebas rápidas (GET) contra los endpoints API v1.</p>
        <button id="run">Ejecutar pruebas</button>
        <div id="output" style="margin-top:20px"></div>
        <script>
          document.getElementById('run').onclick = async function(){
            document.getElementById('output').innerHTML = '<p>Ejecutando...</p>';
            const res = await fetch('/debug/run');
            const data = await res.json();
            document.getElementById('output').innerHTML = '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
          }
        </script>
      </body>
    </html>
    """
    return HTMLResponse(content=html)


@router.get('/debug/run')
async def debug_run():
    results = []
    # Usar TestClient para ejecutar las rutas en un app aislado y evitar deadlocks
    from fastapi_app import create_fastapi_app
    fastapi_app = create_fastapi_app()
    client = TestClient(fastapi_app)
    for method, path in ENDPOINTS:
      t0 = time.time()
      try:
        # TestClient usa métodos lowercase como .get, .post, etc.
        resp = client.request(method, path)
        elapsed = time.time() - t0
        results.append({
          'method': method,
          'path': path,
          'status_code': resp.status_code,
          'ok': 200 <= resp.status_code < 300,
          'elapsed_ms': int(elapsed*1000),
        })
      except Exception as e:
        elapsed = time.time() - t0
        results.append({
          'method': method,
          'path': path,
          'status_code': None,
          'ok': False,
          'error': str(e),
          'elapsed_ms': int(elapsed*1000)
        })
    summary = { 'total': len(results), 'passed': sum(1 for r in results if r.get('ok')), 'results': results }
    return JSONResponse(summary)
