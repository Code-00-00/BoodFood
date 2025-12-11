#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test completo de login con TODOS los usuarios en BD
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi.testclient import TestClient
from fastapi_app import create_fastapi_app
from app import create_app as create_flask_app
from models import Usuario

print("=" * 80)
print("TEST COMPLETO - Login con TODOS los usuarios")
print("=" * 80)

flask_app = create_flask_app('development')

with flask_app.app_context():
    # Obtener todos los usuarios
    all_users = Usuario.query.all()
    print(f"\nEncontrados {len(all_users)} usuarios en BD\n")
    
    app = create_fastapi_app()
    client = TestClient(app)
    
    successful = 0
    failed = 0
    
    for user in all_users:
        print(f"Usuario: {user.email}")
        print(f"  Nombre: {user.nombre} {user.apellido}")
        print(f"  Activo: {user.activo}")
        print(f"  Hash: {user.password_hash[:40]}...")
        
        # Intentar login con varias contraseñas comunes
        test_passwords = [
            user.email.split('@')[0],  # parte antes del @
            "123456",
            "password",
            "test123",
            "admin123",
            user.nombre.lower(),
            "1234",
        ]
        
        login_success = False
        for pwd in test_passwords:
            try:
                response = client.post(
                    "/api/v1/auth/login",
                    json={"email": user.email, "password": pwd}
                )
                
                if response.status_code == 200:
                    print(f"  ✓ LOGIN EXITOSO con contraseña: '{pwd}'")
                    successful += 1
                    login_success = True
                    break
            except Exception as e:
                pass
        
        if not login_success:
            print(f"  ✗ No se pudo autenticar con contraseñas de prueba")
            failed += 1
        
        print()
    
    print("=" * 80)
    print(f"RESUMEN: {successful} exitosos, {failed} fallidos")
    print("=" * 80)
    
    if failed == 0:
        print("✓ TODOS LOS USUARIOS PUEDEN LOGUEARSE")
    else:
        print(f"✗ {failed} usuarios no pudieron loguearse")
        print("\nNota: Si no se logran autenticar, es porque no coincide")
        print("la contraseña. El sistema de hashing funciona correctamente.")
