"""
Smoke test para FastAPI usando TestClient (no requiere que uvicorn esté corriendo).
Ejecuta peticiones contra la app FastAPI importada y muestra resultados en consola.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
from fastapi_app import create_fastapi_app
import time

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


def run_smoke():
    from app import create_app as create_flask_app
    flask_app = create_flask_app('development')
    
    app = create_fastapi_app()
    with flask_app.app_context():
        client = TestClient(app)
        results = []
        for method, path in ENDPOINTS:
            t0 = time.time()
            try:
                resp = client.request(method, path)
                elapsed = time.time() - t0
                ok = 200 <= resp.status_code < 300
                results.append((method, path, resp.status_code, ok, int(elapsed*1000)))
                status_icon = "✓" if ok else "✗"
                print(f"{status_icon} {method} {path} -> {resp.status_code} {int(elapsed*1000)}ms")
            except Exception as e:
                elapsed = time.time() - t0
                results.append((method, path, None, False, int(elapsed*1000), str(e)))
                print(f"✗ {method} {path} -> ERROR: {str(e)[:60]}")
        passed = sum(1 for r in results if r[3])
        print(f'\n✓ Summary: {passed}/{len(results)} passed')


if __name__ == '__main__':
    run_smoke()
