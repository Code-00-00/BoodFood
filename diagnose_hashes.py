#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Diagnóstico de hashes de contraseñas
"""
from app import create_app
from models import Usuario
import bcrypt

app = create_app('development')
with app.app_context():
    users = Usuario.query.limit(5).all()
    print("Análisis de hashes de contraseñas:")
    print("=" * 80)
    
    for u in users:
        print(f"\nEmail: {u.email}")
        print(f"Hash: {u.password_hash[:80]}...")
        
        # Identificar formato
        if u.password_hash.startswith('$2'):
            print("Formato: BCRYPT")
            try:
                # Intentar verificar con bcrypt
                result = bcrypt.checkpw(b"test", u.password_hash.encode('utf-8'))
                print(f"BCrypt validación: {result}")
            except Exception as e:
                print(f"BCrypt error: {str(e)[:60]}")
        elif u.password_hash.startswith('pbkdf2:'):
            print("Formato: PBKDF2 (werkzeug)")
        else:
            print(f"Formato: DESCONOCIDO - Comienza con: {u.password_hash[:20]}")
        
        # Probar credenciales conocidas
        if u.email == 'admin1@gmail.com':
            print("\nProbando contraseña '3144210095'...")
            try:
                # Intentar con bcrypt
                if u.password_hash.startswith('$2'):
                    result = bcrypt.checkpw('3144210095'.encode('utf-8'), u.password_hash.encode('utf-8'))
                    print(f"BCrypt match: {result}")
            except Exception as e:
                print(f"Error: {e}")
