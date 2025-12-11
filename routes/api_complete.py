"""
Endpoints REST completos para todas las tablas de la BD
GET, POST, PUT, DELETE para cada modelo
"""
from flask import Blueprint, jsonify, request
from models import (
    db, Usuario, Mesa, Mesero, Categoria, MenuItem, 
    Servicio, Reserva, Pedido, PedidoItem, 
    Inventario, InventarioMovimiento, Receta
)
from flask_login import login_required, current_user
from datetime import datetime

# Blueprint para endpoints completos
api_complete = Blueprint('api_complete', __name__, url_prefix='/api')

# ==================== USUARIOS ====================
@api_complete.route('/usuarios', methods=['GET'])
def list_usuarios():
    """GET /api/usuarios - Obtener todos los usuarios"""
    try:
        usuarios = Usuario.query.all()
        return jsonify([u.to_dict() for u in usuarios]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/usuarios', methods=['POST'])
def create_usuario():
    """POST /api/usuarios - Crear nuevo usuario"""
    try:
        data = request.get_json()
        if not data or not data.get('email') or not data.get('password'):
            return jsonify({'error': 'Email y password son requeridos'}), 400
        
        # Verificar si email ya existe
        if Usuario.query.filter_by(email=data['email']).first():
            return jsonify({'error': 'El email ya está registrado'}), 409
        
        usuario = Usuario(
            email=data['email'],
            nombre=data.get('nombre', ''),
            apellido=data.get('apellido', ''),
            rol=data.get('rol', 'cliente')
        )
        usuario.set_password(data['password'])
        db.session.add(usuario)
        db.session.commit()
        return jsonify(usuario.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/usuarios/<int:usuario_id>', methods=['GET'])
def get_usuario(usuario_id):
    """GET /api/usuarios/<id> - Obtener usuario específico"""
    try:
        usuario = Usuario.query.get(usuario_id)
        if not usuario:
            return jsonify({'error': 'Usuario no encontrado'}), 404
        return jsonify(usuario.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/usuarios/<int:usuario_id>', methods=['PUT'])
def update_usuario(usuario_id):
    """PUT /api/usuarios/<id> - Actualizar usuario"""
    try:
        usuario = Usuario.query.get(usuario_id)
        if not usuario:
            return jsonify({'error': 'Usuario no encontrado'}), 404
        
        data = request.get_json()
        for key, value in data.items():
            if key == 'password':
                usuario.set_password(value)
            elif hasattr(usuario, key):
                setattr(usuario, key, value)
        
        db.session.commit()
        return jsonify(usuario.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/usuarios/<int:usuario_id>', methods=['DELETE'])
def delete_usuario(usuario_id):
    """DELETE /api/usuarios/<id> - Eliminar usuario"""
    try:
        usuario = Usuario.query.get(usuario_id)
        if not usuario:
            return jsonify({'error': 'Usuario no encontrado'}), 404
        
        db.session.delete(usuario)
        db.session.commit()
        return jsonify({'message': 'Usuario eliminado'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ==================== MESAS ====================
@api_complete.route('/mesas', methods=['GET'])
def list_mesas():
    """GET /api/mesas - Obtener todas las mesas"""
    try:
        mesas = Mesa.query.all()
        return jsonify([m.to_dict() for m in mesas]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/mesas', methods=['POST'])
def create_mesa():
    """POST /api/mesas - Crear nueva mesa"""
    try:
        data = request.get_json()
        if not data or not data.get('numero') or not data.get('capacidad'):
            return jsonify({'error': 'Número y capacidad son requeridos'}), 400
        
        mesa = Mesa(
            numero=data['numero'],
            capacidad=data['capacidad'],
            ubicacion=data.get('ubicacion'),
            tipo=data.get('tipo', 'interior')
        )
        db.session.add(mesa)
        db.session.commit()
        return jsonify(mesa.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/mesas/<int:mesa_id>', methods=['GET'])
def get_mesa(mesa_id):
    """GET /api/mesas/<id> - Obtener mesa específica"""
    try:
        mesa = Mesa.query.get(mesa_id)
        if not mesa:
            return jsonify({'error': 'Mesa no encontrada'}), 404
        return jsonify(mesa.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/mesas/<int:mesa_id>', methods=['PUT'])
def update_mesa(mesa_id):
    """PUT /api/mesas/<id> - Actualizar mesa"""
    try:
        mesa = Mesa.query.get(mesa_id)
        if not mesa:
            return jsonify({'error': 'Mesa no encontrada'}), 404
        
        data = request.get_json()
        for key, value in data.items():
            if hasattr(mesa, key):
                setattr(mesa, key, value)
        
        db.session.commit()
        return jsonify(mesa.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/mesas/<int:mesa_id>', methods=['DELETE'])
def delete_mesa(mesa_id):
    """DELETE /api/mesas/<id> - Eliminar mesa"""
    try:
        mesa = Mesa.query.get(mesa_id)
        if not mesa:
            return jsonify({'error': 'Mesa no encontrada'}), 404
        
        db.session.delete(mesa)
        db.session.commit()
        return jsonify({'message': 'Mesa eliminada'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ==================== MESEROS ====================
@api_complete.route('/meseros', methods=['GET'])
def list_meseros():
    """GET /api/meseros - Obtener todos los meseros"""
    try:
        meseros = Mesero.query.all()
        return jsonify([m.to_dict() for m in meseros]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/meseros', methods=['POST'])
def create_mesero():
    """POST /api/meseros - Crear nuevo mesero"""
    try:
        data = request.get_json()
        if not data or not data.get('nombre'):
            return jsonify({'error': 'Nombre es requerido'}), 400
        
        mesero = Mesero(
            nombre=data['nombre'],
            usuario_id=data.get('usuario_id'),
            foto=data.get('foto'),
            especialidad=data.get('especialidad'),
            disponible=data.get('disponible', True)
        )
        db.session.add(mesero)
        db.session.commit()
        return jsonify(mesero.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/meseros/<int:mesero_id>', methods=['GET'])
def get_mesero(mesero_id):
    """GET /api/meseros/<id> - Obtener mesero específico"""
    try:
        mesero = Mesero.query.get(mesero_id)
        if not mesero:
            return jsonify({'error': 'Mesero no encontrado'}), 404
        return jsonify(mesero.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/meseros/<int:mesero_id>', methods=['PUT'])
def update_mesero(mesero_id):
    """PUT /api/meseros/<id> - Actualizar mesero"""
    try:
        mesero = Mesero.query.get(mesero_id)
        if not mesero:
            return jsonify({'error': 'Mesero no encontrado'}), 404
        
        data = request.get_json()
        for key, value in data.items():
            if hasattr(mesero, key):
                setattr(mesero, key, value)
        
        db.session.commit()
        return jsonify(mesero.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/meseros/<int:mesero_id>', methods=['DELETE'])
def delete_mesero(mesero_id):
    """DELETE /api/meseros/<id> - Eliminar mesero"""
    try:
        mesero = Mesero.query.get(mesero_id)
        if not mesero:
            return jsonify({'error': 'Mesero no encontrado'}), 404
        
        db.session.delete(mesero)
        db.session.commit()
        return jsonify({'message': 'Mesero eliminado'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ==================== CATEGORIAS ====================
@api_complete.route('/categorias', methods=['GET'])
def list_categorias():
    """GET /api/categorias - Obtener todas las categorías"""
    try:
        categorias = Categoria.query.all()
        return jsonify([c.to_dict() for c in categorias]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/categorias', methods=['POST'])
def create_categoria():
    """POST /api/categorias - Crear nueva categoría"""
    try:
        data = request.get_json()
        if not data or not data.get('nombre'):
            return jsonify({'error': 'Nombre es requerido'}), 400
        
        categoria = Categoria(
            nombre=data['nombre'],
            descripcion=data.get('descripcion'),
            orden=data.get('orden', 0)
        )
        db.session.add(categoria)
        db.session.commit()
        return jsonify(categoria.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/categorias/<int:categoria_id>', methods=['GET'])
def get_categoria(categoria_id):
    """GET /api/categorias/<id> - Obtener categoría específica"""
    try:
        categoria = Categoria.query.get(categoria_id)
        if not categoria:
            return jsonify({'error': 'Categoría no encontrada'}), 404
        return jsonify(categoria.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/categorias/<int:categoria_id>', methods=['PUT'])
def update_categoria(categoria_id):
    """PUT /api/categorias/<id> - Actualizar categoría"""
    try:
        categoria = Categoria.query.get(categoria_id)
        if not categoria:
            return jsonify({'error': 'Categoría no encontrada'}), 404
        
        data = request.get_json()
        for key, value in data.items():
            if hasattr(categoria, key):
                setattr(categoria, key, value)
        
        db.session.commit()
        return jsonify(categoria.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/categorias/<int:categoria_id>', methods=['DELETE'])
def delete_categoria(categoria_id):
    """DELETE /api/categorias/<id> - Eliminar categoría"""
    try:
        categoria = Categoria.query.get(categoria_id)
        if not categoria:
            return jsonify({'error': 'Categoría no encontrada'}), 404
        
        db.session.delete(categoria)
        db.session.commit()
        return jsonify({'message': 'Categoría eliminada'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ==================== MENU ITEMS ====================
@api_complete.route('/menu-items', methods=['GET'])
def list_menu_items():
    """GET /api/menu-items - Obtener todos los items del menú"""
    try:
        items = MenuItem.query.all()
        return jsonify([i.to_dict() for i in items]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/menu-items', methods=['POST'])
def create_menu_item():
    """POST /api/menu-items - Crear nuevo item del menú"""
    try:
        data = request.get_json()
        if not data or not data.get('nombre') or not data.get('precio'):
            return jsonify({'error': 'Nombre y precio son requeridos'}), 400
        
        item = MenuItem(
            nombre=data['nombre'],
            precio=data['precio'],
            categoria_id=data.get('categoria_id'),
            descripcion=data.get('descripcion'),
            imagen_url=data.get('imagen_url'),
            disponible=data.get('disponible', True),
            restaurante_id=data.get('restaurante_id', 1)
        )
        db.session.add(item)
        db.session.commit()
        return jsonify(item.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/menu-items/<int:item_id>', methods=['GET'])
def get_menu_item(item_id):
    """GET /api/menu-items/<id> - Obtener item del menú específico"""
    try:
        item = MenuItem.query.get(item_id)
        if not item:
            return jsonify({'error': 'Item de menú no encontrado'}), 404
        return jsonify(item.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/menu-items/<int:item_id>', methods=['PUT'])
def update_menu_item(item_id):
    """PUT /api/menu-items/<id> - Actualizar item del menú"""
    try:
        item = MenuItem.query.get(item_id)
        if not item:
            return jsonify({'error': 'Item de menú no encontrado'}), 404
        
        data = request.get_json()
        for key, value in data.items():
            if hasattr(item, key):
                setattr(item, key, value)
        
        db.session.commit()
        return jsonify(item.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/menu-items/<int:item_id>', methods=['DELETE'])
def delete_menu_item(item_id):
    """DELETE /api/menu-items/<id> - Eliminar item del menú"""
    try:
        item = MenuItem.query.get(item_id)
        if not item:
            return jsonify({'error': 'Item de menú no encontrado'}), 404
        
        db.session.delete(item)
        db.session.commit()
        return jsonify({'message': 'Item de menú eliminado'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ==================== SERVICIOS ====================
@api_complete.route('/servicios', methods=['GET'])
def list_servicios():
    """GET /api/servicios - Obtener todos los servicios"""
    try:
        servicios = Servicio.query.all()
        return jsonify([s.to_dict() for s in servicios]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/servicios', methods=['POST'])
def create_servicio():
    """POST /api/servicios - Crear nuevo servicio"""
    try:
        data = request.get_json()
        if not data or not data.get('nombre') or not data.get('precio') or not data.get('tipo'):
            return jsonify({'error': 'Nombre, precio y tipo son requeridos'}), 400
        
        servicio = Servicio(
            nombre=data['nombre'],
            precio=data['precio'],
            tipo=data['tipo'],
            descripcion=data.get('descripcion'),
            capacidad=data.get('capacidad'),
            disponible=data.get('disponible', True)
        )
        db.session.add(servicio)
        db.session.commit()
        return jsonify(servicio.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/servicios/<int:servicio_id>', methods=['GET'])
def get_servicio(servicio_id):
    """GET /api/servicios/<id> - Obtener servicio específico"""
    try:
        servicio = Servicio.query.get(servicio_id)
        if not servicio:
            return jsonify({'error': 'Servicio no encontrado'}), 404
        return jsonify(servicio.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/servicios/<int:servicio_id>', methods=['PUT'])
def update_servicio(servicio_id):
    """PUT /api/servicios/<id> - Actualizar servicio"""
    try:
        servicio = Servicio.query.get(servicio_id)
        if not servicio:
            return jsonify({'error': 'Servicio no encontrado'}), 404
        
        data = request.get_json()
        for key, value in data.items():
            if hasattr(servicio, key):
                setattr(servicio, key, value)
        
        db.session.commit()
        return jsonify(servicio.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/servicios/<int:servicio_id>', methods=['DELETE'])
def delete_servicio(servicio_id):
    """DELETE /api/servicios/<id> - Eliminar servicio"""
    try:
        servicio = Servicio.query.get(servicio_id)
        if not servicio:
            return jsonify({'error': 'Servicio no encontrado'}), 404
        
        db.session.delete(servicio)
        db.session.commit()
        return jsonify({'message': 'Servicio eliminado'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ==================== RESERVAS ====================
@api_complete.route('/reservas', methods=['GET'])
def list_reservas():
    """GET /api/reservas - Obtener todas las reservas"""
    try:
        reservas = Reserva.query.all()
        return jsonify([r.to_dict() for r in reservas]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/reservas', methods=['POST'])
@login_required
def create_reserva():
    """POST /api/reservas - Crear nueva reserva"""
    try:
        data = request.get_json()
        if not data or not data.get('fecha') or not data.get('hora'):
            return jsonify({'error': 'Fecha y hora son requeridas'}), 400
        
        reserva = Reserva(
            usuario_id=current_user.id,
            fecha=data['fecha'],
            hora=data['hora'],
            numero_personas=data.get('numero_personas', 1),
            nombre_reserva=data.get('nombre_reserva'),
            email_reserva=data.get('email_reserva'),
            telefono_reserva=data.get('telefono_reserva'),
            notas_especiales=data.get('notas_especiales'),
            estado=data.get('estado', 'pendiente'),
            restaurante_id=data.get('restaurante_id', 1)
        )
        db.session.add(reserva)
        db.session.commit()
        return jsonify(reserva.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/reservas/<int:reserva_id>', methods=['GET'])
def get_reserva(reserva_id):
    """GET /api/reservas/<id> - Obtener reserva específica"""
    try:
        reserva = Reserva.query.get(reserva_id)
        if not reserva:
            return jsonify({'error': 'Reserva no encontrada'}), 404
        return jsonify(reserva.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/reservas/<int:reserva_id>', methods=['PUT'])
def update_reserva(reserva_id):
    """PUT /api/reservas/<id> - Actualizar reserva"""
    try:
        reserva = Reserva.query.get(reserva_id)
        if not reserva:
            return jsonify({'error': 'Reserva no encontrada'}), 404
        
        data = request.get_json()
        for key, value in data.items():
            if hasattr(reserva, key):
                setattr(reserva, key, value)
        
        db.session.commit()
        return jsonify(reserva.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/reservas/<int:reserva_id>', methods=['DELETE'])
def delete_reserva(reserva_id):
    """DELETE /api/reservas/<id> - Eliminar reserva"""
    try:
        reserva = Reserva.query.get(reserva_id)
        if not reserva:
            return jsonify({'error': 'Reserva no encontrada'}), 404
        
        db.session.delete(reserva)
        db.session.commit()
        return jsonify({'message': 'Reserva eliminada'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ==================== PEDIDOS ====================
@api_complete.route('/pedidos', methods=['GET'])
def list_pedidos():
    """GET /api/pedidos - Obtener todos los pedidos"""
    try:
        pedidos = Pedido.query.all()
        return jsonify([p.to_dict() for p in pedidos]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/pedidos', methods=['POST'])
@login_required
def create_pedido():
    """POST /api/pedidos - Crear nuevo pedido"""
    try:
        data = request.get_json()
        if not data or not data.get('total'):
            return jsonify({'error': 'Total es requerido'}), 400
        
        pedido = Pedido(
            usuario_id=current_user.id,
            total=data['total'],
            subtotal=data.get('subtotal', data['total']),
            metodo_pago=data.get('metodo_pago', 'efectivo'),
            estado=data.get('estado', 'pendiente'),
            tipo_servicio=data.get('tipo_servicio', 'mesa'),
            restaurante_id=data.get('restaurante_id', 1)
        )
        db.session.add(pedido)
        db.session.commit()
        return jsonify(pedido.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/pedidos/<int:pedido_id>', methods=['GET'])
def get_pedido(pedido_id):
    """GET /api/pedidos/<id> - Obtener pedido específico"""
    try:
        pedido = Pedido.query.get(pedido_id)
        if not pedido:
            return jsonify({'error': 'Pedido no encontrado'}), 404
        return jsonify(pedido.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/pedidos/<int:pedido_id>', methods=['PUT'])
def update_pedido(pedido_id):
    """PUT /api/pedidos/<id> - Actualizar pedido"""
    try:
        pedido = Pedido.query.get(pedido_id)
        if not pedido:
            return jsonify({'error': 'Pedido no encontrado'}), 404
        
        data = request.get_json()
        for key, value in data.items():
            if hasattr(pedido, key):
                setattr(pedido, key, value)
        
        db.session.commit()
        return jsonify(pedido.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/pedidos/<int:pedido_id>', methods=['DELETE'])
def delete_pedido(pedido_id):
    """DELETE /api/pedidos/<id> - Eliminar pedido"""
    try:
        pedido = Pedido.query.get(pedido_id)
        if not pedido:
            return jsonify({'error': 'Pedido no encontrado'}), 404
        
        db.session.delete(pedido)
        db.session.commit()
        return jsonify({'message': 'Pedido eliminado'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ==================== PEDIDO ITEMS ====================
@api_complete.route('/pedidos/<int:pedido_id>/items', methods=['GET'])
def get_pedido_items(pedido_id):
    """GET /api/pedidos/<id>/items - Obtener items de un pedido"""
    try:
        items = PedidoItem.query.filter_by(pedido_id=pedido_id).all()
        return jsonify([i.to_dict() for i in items]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/pedidos/<int:pedido_id>/items', methods=['POST'])
def add_pedido_item(pedido_id):
    """POST /api/pedidos/<id>/items - Agregar item a un pedido"""
    try:
        pedido = Pedido.query.get(pedido_id)
        if not pedido:
            return jsonify({'error': 'Pedido no encontrado'}), 404
        
        data = request.get_json()
        if not data or not data.get('menu_item_id') or not data.get('cantidad'):
            return jsonify({'error': 'menu_item_id y cantidad son requeridos'}), 400
        
        menu_item = MenuItem.query.get(data['menu_item_id'])
        if not menu_item:
            return jsonify({'error': 'Item de menú no encontrado'}), 404
        
        item = PedidoItem(
            pedido_id=pedido_id,
            menu_item_id=data['menu_item_id'],
            nombre_item=menu_item.nombre,
            descripcion_item=menu_item.descripcion,
            cantidad=data['cantidad'],
            precio_unitario=menu_item.precio,
            subtotal=float(menu_item.precio) * int(data['cantidad'])
        )
        db.session.add(item)
        db.session.commit()
        return jsonify(item.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/pedidos/<int:pedido_id>/items/<int:menu_item_id>', methods=['DELETE'])
def remove_pedido_item(pedido_id, menu_item_id):
    """DELETE /api/pedidos/<id>/items/<menu_item_id> - Eliminar item de un pedido"""
    try:
        item = PedidoItem.query.filter_by(
            pedido_id=pedido_id, 
            menu_item_id=menu_item_id
        ).first()
        if not item:
            return jsonify({'error': 'Item no encontrado'}), 404
        
        db.session.delete(item)
        db.session.commit()
        return jsonify({'message': 'Item eliminado del pedido'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ==================== INVENTARIO ====================
@api_complete.route('/inventario', methods=['GET'])
def list_inventario():
    """GET /api/inventario - Obtener todo el inventario"""
    try:
        items = Inventario.query.all()
        return jsonify([i.to_dict() for i in items]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/inventario', methods=['POST'])
def create_inventario_item():
    """POST /api/inventario - Crear nuevo item de inventario"""
    try:
        data = request.get_json()
        if not data or not data.get('nombre') or not data.get('cantidad'):
            return jsonify({'error': 'Nombre y cantidad son requeridos'}), 400
        
        item = Inventario(
            nombre=data['nombre'],
            cantidad=data['cantidad'],
            unidad=data.get('unidad', 'unidad'),
            descripcion=data.get('descripcion'),
            precio_unitario=data.get('precio_unitario'),
            stock_minimo=data.get('stock_minimo', 0)
        )
        db.session.add(item)
        db.session.commit()
        return jsonify(item.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/inventario/<int:item_id>', methods=['GET'])
def get_inventario_item(item_id):
    """GET /api/inventario/<id> - Obtener item de inventario específico"""
    try:
        item = Inventario.query.get(item_id)
        if not item:
            return jsonify({'error': 'Item de inventario no encontrado'}), 404
        return jsonify(item.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/inventario/<int:item_id>', methods=['PUT'])
def update_inventario_item(item_id):
    """PUT /api/inventario/<id> - Actualizar item de inventario"""
    try:
        item = Inventario.query.get(item_id)
        if not item:
            return jsonify({'error': 'Item de inventario no encontrado'}), 404
        
        data = request.get_json()
        for key, value in data.items():
            if hasattr(item, key):
                setattr(item, key, value)
        
        db.session.commit()
        return jsonify(item.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/inventario/<int:item_id>', methods=['DELETE'])
def delete_inventario_item(item_id):
    """DELETE /api/inventario/<id> - Eliminar item de inventario"""
    try:
        item = Inventario.query.get(item_id)
        if not item:
            return jsonify({'error': 'Item de inventario no encontrado'}), 404
        
        db.session.delete(item)
        db.session.commit()
        return jsonify({'message': 'Item de inventario eliminado'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ==================== INVENTARIO MOVIMIENTOS ====================
@api_complete.route('/inventario-movimientos', methods=['GET'])
def list_inventario_movimientos():
    """GET /api/inventario-movimientos - Obtener todos los movimientos de inventario"""
    try:
        movimientos = InventarioMovimiento.query.all()
        return jsonify([m.to_dict() for m in movimientos]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/inventario-movimientos', methods=['POST'])
def create_inventario_movimiento():
    """POST /api/inventario-movimientos - Crear nuevo movimiento de inventario"""
    try:
        data = request.get_json()
        if not data or not data.get('inventario_id') or not data.get('tipo') or not data.get('cantidad'):
            return jsonify({'error': 'inventario_id, tipo y cantidad son requeridos'}), 400
        
        if data['tipo'] not in ['entrada', 'salida']:
            return jsonify({'error': 'Tipo debe ser "entrada" o "salida"'}), 400
        
        inventario = Inventario.query.get(data['inventario_id'])
        if not inventario:
            return jsonify({'error': 'Item de inventario no encontrado'}), 404
        
        movimiento = InventarioMovimiento(
            inventario_id=data['inventario_id'],
            tipo=data['tipo'],
            cantidad=data['cantidad'],
            usuario_id=data.get('usuario_id'),
            notas=data.get('notas')
        )
        
        # Actualizar cantidad en inventario
        if data['tipo'] == 'entrada':
            inventario.cantidad += data['cantidad']
        else:
            inventario.cantidad -= data['cantidad']
        
        db.session.add(movimiento)
        db.session.commit()
        return jsonify(movimiento.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/inventario-movimientos/<int:movimiento_id>', methods=['GET'])
def get_inventario_movimiento(movimiento_id):
    """GET /api/inventario-movimientos/<id> - Obtener movimiento específico"""
    try:
        movimiento = InventarioMovimiento.query.get(movimiento_id)
        if not movimiento:
            return jsonify({'error': 'Movimiento de inventario no encontrado'}), 404
        return jsonify(movimiento.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== RECETAS ====================
@api_complete.route('/recetas', methods=['GET'])
def list_recetas():
    """GET /api/recetas - Obtener todas las recetas"""
    try:
        recetas = Receta.query.all()
        return jsonify([r.to_dict() for r in recetas]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/recetas', methods=['POST'])
def create_receta():
    """POST /api/recetas - Crear nueva receta"""
    try:
        data = request.get_json()
        if not data or not data.get('menu_item_id') or not data.get('inventario_id') or not data.get('cantidad_usada'):
            return jsonify({'error': 'menu_item_id, inventario_id y cantidad_usada son requeridos'}), 400
        
        menu_item = MenuItem.query.get(data['menu_item_id'])
        if not menu_item:
            return jsonify({'error': 'Item de menú no encontrado'}), 404
        
        inventario = Inventario.query.get(data['inventario_id'])
        if not inventario:
            return jsonify({'error': 'Item de inventario no encontrado'}), 404
        
        receta = Receta(
            menu_item_id=data['menu_item_id'],
            inventario_id=data['inventario_id'],
            cantidad_usada=data['cantidad_usada']
        )
        db.session.add(receta)
        db.session.commit()
        return jsonify(receta.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/recetas/<int:receta_id>', methods=['GET'])
def get_receta(receta_id):
    """GET /api/recetas/<id> - Obtener receta específica"""
    try:
        receta = Receta.query.get(receta_id)
        if not receta:
            return jsonify({'error': 'Receta no encontrada'}), 404
        return jsonify(receta.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_complete.route('/recetas/<int:receta_id>', methods=['PUT'])
def update_receta(receta_id):
    """PUT /api/recetas/<id> - Actualizar receta"""
    try:
        receta = Receta.query.get(receta_id)
        if not receta:
            return jsonify({'error': 'Receta no encontrada'}), 404
        
        data = request.get_json()
        for key, value in data.items():
            if hasattr(receta, key):
                setattr(receta, key, value)
        
        db.session.commit()
        return jsonify(receta.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@api_complete.route('/recetas/<int:receta_id>', methods=['DELETE'])
def delete_receta(receta_id):
    """DELETE /api/recetas/<id> - Eliminar receta"""
    try:
        receta = Receta.query.get(receta_id)
        if not receta:
            return jsonify({'error': 'Receta no encontrada'}), 404
        
        db.session.delete(receta)
        db.session.commit()
        return jsonify({'message': 'Receta eliminada'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
