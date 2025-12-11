"""
FastAPI App - Módulo principal
Sistema de API REST moderno para BoodFood
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from contextlib import asynccontextmanager
from app import create_app as create_flask_app

# Importar rutas desde la nueva carpeta `routers`
from fastapi_app.routers import mesas, menu, pedidos, reservas, usuarios, auth
# Routers añadidos: funcionalidades faltantes
from fastapi_app.routers import categorias, servicios, inventario, inventario_movimientos, recetas, pedido_items, meseros, piscina, debug_tests

# Variable global para mantener la app de Flask
_flask_app = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manejo del ciclo de vida de la aplicación"""
    # Startup
    print("🚀 FastAPI iniciando...")

    # Crear una instancia mínima de la aplicación Flask y establecer el
    # contexto de aplicación para que Flask-SQLAlchemy funcione correctamente
    global _flask_app
    try:
        _flask_app = create_flask_app('development')
        print("✅ Flask app creada para uso en endpoints")
    except Exception as e:
        print(f"⚠️ Error creando Flask app: {e}")

    yield

    # Shutdown
    print("👋 FastAPI cerrando...")


class FlaskContextMiddleware(BaseHTTPMiddleware):
    """Middleware que inyecta el contexto de Flask en cada petición"""
    async def dispatch(self, request: Request, call_next):
        global _flask_app
        if _flask_app:
            with _flask_app.app_context():
                response = await call_next(request)
                return response
        else:
            response = await call_next(request)
            return response


def create_fastapi_app():
    """Factory para crear la aplicación FastAPI"""
    
    app = FastAPI(
        title="BoodFood API",
        description="API REST moderna para sistema de gestión de restaurante",
        version="1.0.0",
        lifespan=lifespan,
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json"
    )
    
    # Añadir middleware para inyectar contexto de Flask
    app.add_middleware(FlaskContextMiddleware)
    
    # Configurar CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # En producción, especificar dominios
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Registrar rutas
    app.include_router(auth.router, prefix="/api/v1", tags=["Autenticación"])
    app.include_router(mesas.router, prefix="/api/v1", tags=["Mesas"])
    app.include_router(menu.router, prefix="/api/v1", tags=["Menú"])
    app.include_router(pedidos.router, prefix="/api/v1", tags=["Pedidos"])
    app.include_router(reservas.router, prefix="/api/v1", tags=["Reservas"])
    app.include_router(usuarios.router, prefix="/api/v1", tags=["Usuarios"])
    # Routers nuevos para completar los endpoints
    app.include_router(categorias.router, prefix="/api/v1", tags=["Categorías"])
    app.include_router(servicios.router, prefix="/api/v1", tags=["Servicios"])
    app.include_router(inventario.router, prefix="/api/v1", tags=["Inventario"])
    app.include_router(inventario_movimientos.router, prefix="/api/v1", tags=["Inventario Movimientos"])
    app.include_router(recetas.router, prefix="/api/v1", tags=["Recetas"])
    app.include_router(pedido_items.router, prefix="/api/v1", tags=["Pedido Items"])
    app.include_router(meseros.router, prefix="/api/v1", tags=["Meseros"])
    app.include_router(piscina.router, prefix="/api/v1", tags=["Piscina"])
    # Router para pruebas/debug (UI + runner)
    app.include_router(debug_tests.router, prefix="", tags=["Debug Tests"])
    
    # Ruta raíz
    @app.get("/api")
    async def root():
        return {
            "message": "BoodFood API v1.0",
            "status": "online",
            "docs": "/api/docs",
            "endpoints": {
                "auth": "/api/v1/auth",
                "mesas": "/api/v1/mesas",
                "menu": "/api/v1/menu",
                "pedidos": "/api/v1/pedidos",
                "reservas": "/api/v1/reservas",
                "usuarios": "/api/v1/usuarios"
            }
        }
    
    # Manejador de errores
    @app.exception_handler(Exception)
    async def global_exception_handler(request, exc):
        return JSONResponse(
            status_code=500,
            content={
                "error": "Error interno del servidor",
                "detail": str(exc)
            }
        )
    
    return app
