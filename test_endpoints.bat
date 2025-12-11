@echo off
REM Script para probar los endpoints REST de BoodFood
REM Requisito: curl debe estar disponible en el PATH

set BASE_URL=http://localhost:5000/api

echo.
echo ===== PRUEBAS DE ENDPOINTS REST =====
echo Base URL: %BASE_URL%
echo.

REM Test 1: Obtener todos los usuarios
echo [1/8] GET /api/usuarios
curl -s %BASE_URL%/usuarios | findstr /I "id email" | head -5
echo.

REM Test 2: Obtener todas las categorías
echo [2/8] GET /api/categorias
curl -s %BASE_URL%/categorias | findstr /I "id nombre" | head -5
echo.

REM Test 3: Obtener todos los menu items
echo [3/8] GET /api/menu-items
curl -s %BASE_URL%/menu-items | findstr /I "id nombre precio" | head -5
echo.

REM Test 4: Obtener todas las mesas
echo [4/8] GET /api/mesas
curl -s %BASE_URL%/mesas | findstr /I "id numero capacidad" | head -5
echo.

REM Test 5: Obtener todos los servicios
echo [5/8] GET /api/servicios
curl -s %BASE_URL%/servicios | findstr /I "id nombre precio tipo" | head -5
echo.

REM Test 6: Obtener inventario
echo [6/8] GET /api/inventario
curl -s %BASE_URL%/inventario | findstr /I "id nombre cantidad" | head -5
echo.

REM Test 7: Obtener recetas
echo [7/8] GET /api/recetas
curl -s %BASE_URL%/recetas | findstr /I "id menu_item_id" | head -5
echo.

REM Test 8: Obtener movimientos de inventario
echo [8/8] GET /api/inventario-movimientos
curl -s %BASE_URL%/inventario-movimientos | findstr /I "id inventario_id tipo" | head -5
echo.

echo ===== PRUEBAS COMPLETADAS =====
echo.
echo Para más detalles, ver API_ENDPOINTS.md
echo.
