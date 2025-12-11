#!/usr/bin/env python
"""Script para verificar conteo de registros en tablas problemáticas"""
from app import create_app
from models import Mesa, Pedido

app = create_app()

with app.app_context():
    mesas_count = Mesa.query.count()
    pedidos_count = Pedido.query.count()
    
    print(f"Mesas en BD: {mesas_count}")
    print(f"Pedidos en BD: {pedidos_count}")
    
    if mesas_count > 1000:
        print(f"WARNING: Muchas mesas ({mesas_count}), puede causar timeout")
    if pedidos_count > 1000:
        print(f"WARNING: Muchos pedidos ({pedidos_count}), puede causar timeout")
