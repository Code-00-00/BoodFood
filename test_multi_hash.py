#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test de login con múltiples formatos de hash
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi.testclient import TestClient
from fastapi_app import create_fastapi_app
from app import create_app as create_flask_app
import json

print("=" * 80)
print("TEST DE LOGIN - Multiples formatos de hash")
print("=" * 80)

flask_app = create_flask_app('development')

with flask_app.app_context():
    app = create_fastapi_app()
    client = TestClient(app)
    
    # Usuarios con diferentes formatos de hash
    test_cases = [
        {
            "nombre": "SCRYPT - admin@boodfood.com / admin123",
            "email": "admin@boodfood.com",
            "password": "admin123"
        },
        {
            "nombre": "BCRYPT - admin1@gmail.com / 3144210095",
            "email": "admin1@gmail.com",
            "password": "3144210095"
        },
        {
            "nombre": "BCRYPT con espacio al inicio - admin1@gmail.com / 3144210095",
            "email": " admin1@gmail.com",  # Con espacio
            "password": "3144210095"
        },
        {
            "nombre": "PBKDF2 - vargasbrandon076@gmail.com / (contraseña unknown)",
            "email": "vargasbrandon076@gmail.com",
            "password": "test123"  # Intentará fallar
        },
    ]
    
    for test in test_cases:
        print(f"\n{test['nombre']}")
        print("-" * 80)
        
        try:
            response = client.post(
                "/api/v1/auth/login",
                json={"email": test["email"], "password": test["password"]}
            )
            
            print(f"Status: {response.status_code}")
            data = response.json()
            
            if response.status_code == 200:
                print(f"OK - LOGIN EXITOSO")
                print(f"Token: {data.get('access_token', '')[:40]}...")
                print(f"Usuario: {data.get('user', {}).get('nombre', 'Unknown')}")
            elif response.status_code == 401:
                print(f"CREDENCIALES INVALIDAS")
                print(f"Detail: {data.get('detail', '')}")
            else:
                print(f"ERROR: {response.status_code}")
                print(f"Response: {json.dumps(data, indent=2)[:200]}...")
                
        except Exception as e:
            print(f"ERROR EN REQUEST: {e}")

print("\n" + "=" * 80)
print("Test completado")
print("=" * 80)
