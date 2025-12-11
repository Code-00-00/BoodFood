# API REST - ENDPOINTS COMPLETOS

## 📋 Resumen

Se han creado endpoints REST completos (GET, POST, PUT, DELETE) para todas las 12 tablas de la base de datos.

Todos los endpoints están bajo el prefijo `/api/`.

---

## 🔐 USUARIOS - `/api/usuarios`

| Método | Endpoint | Descripción | Auth |
|--------|----------|-------------|------|
| GET | `/api/usuarios` | Obtener todos los usuarios | - |
| POST | `/api/usuarios` | Crear nuevo usuario | - |
| GET | `/api/usuarios/<id>` | Obtener usuario específico | - |
| PUT | `/api/usuarios/<id>` | Actualizar usuario | - |
| DELETE | `/api/usuarios/<id>` | Eliminar usuario | - |

### Ejemplos:
```bash
# Crear usuario
curl -X POST http://localhost:5000/api/usuarios \
  -H "Content-Type: application/json" \
  -d '{
    "email": "usuario@example.com",
    "password": "segura123",
    "nombre": "Juan",
    "apellido": "Pérez",
    "rol": "cliente"
  }'

# Obtener todos
curl http://localhost:5000/api/usuarios

# Actualizar
curl -X PUT http://localhost:5000/api/usuarios/1 \
  -H "Content-Type: application/json" \
  -d '{"nombre": "Juan Carlos"}'
```

---

## 🪑 MESAS - `/api/mesas`

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/mesas` | Obtener todas las mesas |
| POST | `/api/mesas` | Crear nueva mesa |
| GET | `/api/mesas/<id>` | Obtener mesa específica |
| PUT | `/api/mesas/<id>` | Actualizar mesa |
| DELETE | `/api/mesas/<id>` | Eliminar mesa |

### Ejemplos:
```bash
# Crear mesa
curl -X POST http://localhost:5000/api/mesas \
  -H "Content-Type: application/json" \
  -d '{
    "numero": 5,
    "capacidad": 4,
    "ubicacion": "Terraza A",
    "tipo": "interior"
  }'

# Actualizar disponibilidad
curl -X PUT http://localhost:5000/api/mesas/1 \
  -H "Content-Type: application/json" \
  -d '{"disponible": false}'
```

---

## 👨‍🍳 MESEROS - `/api/meseros`

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/meseros` | Obtener todos los meseros |
| POST | `/api/meseros` | Crear nuevo mesero |
| GET | `/api/meseros/<id>` | Obtener mesero específico |
| PUT | `/api/meseros/<id>` | Actualizar mesero |
| DELETE | `/api/meseros/<id>` | Eliminar mesero |

---

## 📂 CATEGORIAS - `/api/categorias`

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/categorias` | Obtener todas las categorías |
| POST | `/api/categorias` | Crear nueva categoría |
| GET | `/api/categorias/<id>` | Obtener categoría específica |
| PUT | `/api/categorias/<id>` | Actualizar categoría |
| DELETE | `/api/categorias/<id>` | Eliminar categoría |

### Ejemplo:
```bash
curl -X POST http://localhost:5000/api/categorias \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Postres",
    "descripcion": "Postres deliciosos",
    "orden": 5
  }'
```

---

## 🍽️ MENU ITEMS - `/api/menu-items`

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/menu-items` | Obtener todos los items |
| POST | `/api/menu-items` | Crear nuevo item |
| GET | `/api/menu-items/<id>` | Obtener item específico |
| PUT | `/api/menu-items/<id>` | Actualizar item |
| DELETE | `/api/menu-items/<id>` | Eliminar item |

### Ejemplo:
```bash
curl -X POST http://localhost:5000/api/menu-items \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Hamburguesa Premium",
    "precio": 12.50,
    "categoria_id": 1,
    "descripcion": "Hamburguesa con queso",
    "disponible": true
  }'
```

---

## 🏊 SERVICIOS - `/api/servicios`

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/servicios` | Obtener todos los servicios |
| POST | `/api/servicios` | Crear nuevo servicio |
| GET | `/api/servicios/<id>` | Obtener servicio específico |
| PUT | `/api/servicios/<id>` | Actualizar servicio |
| DELETE | `/api/servicios/<id>` | Eliminar servicio |

### Ejemplo:
```bash
curl -X POST http://localhost:5000/api/servicios \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Acceso Piscina",
    "precio": 25.00,
    "tipo": "piscina",
    "capacidad": 50,
    "disponible": true
  }'
```

---

## 📅 RESERVAS - `/api/reservas`

| Método | Endpoint | Descripción | Auth |
|--------|----------|-------------|------|
| GET | `/api/reservas` | Obtener todas las reservas | - |
| POST | `/api/reservas` | Crear nueva reserva | ✓ |
| GET | `/api/reservas/<id>` | Obtener reserva específica | - |
| PUT | `/api/reservas/<id>` | Actualizar reserva | - |
| DELETE | `/api/reservas/<id>` | Eliminar reserva | - |

### Ejemplo:
```bash
curl -X POST http://localhost:5000/api/reservas \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TOKEN" \
  -d '{
    "fecha": "2025-12-20",
    "hora": "19:00",
    "numero_personas": 4,
    "nombre_reserva": "Juan Pérez",
    "telefono_reserva": "555-1234"
  }'
```

---

## 🛒 PEDIDOS - `/api/pedidos`

| Método | Endpoint | Descripción | Auth |
|--------|----------|-------------|------|
| GET | `/api/pedidos` | Obtener todos los pedidos | - |
| POST | `/api/pedidos` | Crear nuevo pedido | ✓ |
| GET | `/api/pedidos/<id>` | Obtener pedido específico | - |
| PUT | `/api/pedidos/<id>` | Actualizar pedido | - |
| DELETE | `/api/pedidos/<id>` | Eliminar pedido | - |

### Ejemplo:
```bash
curl -X POST http://localhost:5000/api/pedidos \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TOKEN" \
  -d '{
    "total": 45.50,
    "metodo_pago": "tarjeta",
    "tipo_servicio": "mesa"
  }'
```

---

## 📦 PEDIDOS ITEMS - `/api/pedidos/<pedido_id>/items`

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/pedidos/<id>/items` | Obtener items de un pedido |
| POST | `/api/pedidos/<id>/items` | Agregar item a pedido |
| DELETE | `/api/pedidos/<id>/items/<menu_item_id>` | Eliminar item de pedido |

### Ejemplo:
```bash
# Agregar item a pedido
curl -X POST http://localhost:5000/api/pedidos/1/items \
  -H "Content-Type: application/json" \
  -d '{
    "menu_item_id": 5,
    "cantidad": 2
  }'

# Eliminar item
curl -X DELETE http://localhost:5000/api/pedidos/1/items/5
```

---

## 📦 INVENTARIO - `/api/inventario`

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/inventario` | Obtener todo el inventario |
| POST | `/api/inventario` | Crear item de inventario |
| GET | `/api/inventario/<id>` | Obtener item específico |
| PUT | `/api/inventario/<id>` | Actualizar item |
| DELETE | `/api/inventario/<id>` | Eliminar item |

### Ejemplo:
```bash
curl -X POST http://localhost:5000/api/inventario \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Harina",
    "cantidad": 50,
    "unidad": "kg",
    "precio_unitario": 2.50,
    "stock_minimo": 10
  }'
```

---

## 📊 INVENTARIO MOVIMIENTOS - `/api/inventario-movimientos`

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/inventario-movimientos` | Obtener todos los movimientos |
| POST | `/api/inventario-movimientos` | Crear movimiento |
| GET | `/api/inventario-movimientos/<id>` | Obtener movimiento específico |

### Ejemplo:
```bash
# Registrar entrada de inventario
curl -X POST http://localhost:5000/api/inventario-movimientos \
  -H "Content-Type: application/json" \
  -d '{
    "inventario_id": 1,
    "tipo": "entrada",
    "cantidad": 20,
    "notas": "Compra a proveedor XYZ"
  }'

# Registrar salida (uso en receta)
curl -X POST http://localhost:5000/api/inventario-movimientos \
  -H "Content-Type: application/json" \
  -d '{
    "inventario_id": 1,
    "tipo": "salida",
    "cantidad": 5,
    "notas": "Usado en hamburguesas"
  }'
```

---

## 📖 RECETAS - `/api/recetas`

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/recetas` | Obtener todas las recetas |
| POST | `/api/recetas` | Crear nueva receta |
| GET | `/api/recetas/<id>` | Obtener receta específica |
| PUT | `/api/recetas/<id>` | Actualizar receta |
| DELETE | `/api/recetas/<id>` | Eliminar receta |

### Ejemplo:
```bash
# Crear receta para Hamburguesa
curl -X POST http://localhost:5000/api/recetas \
  -H "Content-Type: application/json" \
  -d '{
    "menu_item_id": 1,
    "inventario_id": 5,
    "cantidad_usada": 0.2
  }'
```

---

## 🔑 Autenticación

Para endpoints que requieren autenticación (`POST /reservas` y `POST /pedidos`), incluir:

```bash
-H "Authorization: Bearer YOUR_JWT_TOKEN"
```

O si se usa sesión:
```bash
# Los cookies de sesión se incluyen automáticamente
```

---

## 📝 Códigos de Respuesta

| Código | Significado |
|--------|------------|
| 200 | OK - Operación exitosa |
| 201 | Created - Recurso creado |
| 400 | Bad Request - Datos inválidos |
| 404 | Not Found - Recurso no encontrado |
| 409 | Conflict - El recurso ya existe |
| 500 | Server Error - Error del servidor |

---

## ✨ Mejoras Realizadas

✅ Endpoints completos (GET, POST, PUT, DELETE) para todas las 12 tablas  
✅ Validaciones de entrada  
✅ Manejo de errores consistente  
✅ Autenticación en endpoints sensibles  
✅ Relaciones automáticas (ej: PedidoItems obtiene datos de MenuItem)  
✅ Actualización automática de inventario en movimientos  
✅ Respuestas JSON estructuradas  

---

## 🧪 Testing

Para probar los endpoints, puedes usar:

1. **cURL** (línea de comandos)
2. **Postman** (GUI)
3. **Thunder Client** (VS Code)
4. **REST Client** (VS Code extension)

Ejemplo con REST Client en un archivo `.http`:

```http
### Obtener usuarios
GET http://localhost:5000/api/usuarios

### Crear usuario
POST http://localhost:5000/api/usuarios
Content-Type: application/json

{
  "email": "nuevo@example.com",
  "password": "pass123",
  "nombre": "Nuevo",
  "rol": "cliente"
}
```

---

**Fecha de Creación**: 11 de Diciembre de 2025  
**Última Actualización**: 11 de Diciembre de 2025
