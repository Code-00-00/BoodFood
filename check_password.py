#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Verificar contraseña del usuario admin
"""
from app import create_app
from models import Usuario
from werkzeug.security import check_password_hash

app = create_app('development')
with app.app_context():
    user = Usuario.query.filter_by(email='admin@boodfood.com').first()
    if user:
        print(f'Usuario: {user.nombre}')
        print(f'Email: {user.email}')
        print(f'Password hash: {user.password_hash[:60]}...')
        
        is_valid = check_password_hash(user.password_hash, "admin123")
        print(f'¿La contraseña admin123 es válida?: {is_valid}')
        
        if not is_valid:
            print("\n⚠️ La contraseña NO coincide. Probando otras:")
            test_passwords = ["admin", "123456", "password", "admin123", "Admin123", "ADMIN123"]
            for pwd in test_passwords:
                result = check_password_hash(user.password_hash, pwd)
                print(f'  - {pwd}: {result}')
    else:
        print('Usuario no encontrado')
