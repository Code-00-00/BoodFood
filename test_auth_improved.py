#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test mejorado de autenticación con manejo detallado de errores
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi.testclient import TestClient
from fastapi_app import create_fastapi_app
from app import create_app as create_flask_app
import json

print("=" * 70)
print("TEST DE AUTENTICACION - FASTAPI (Mejorado)")
print("=" * 70)

# Crear contexto de Flask
flask_app = create_flask_app('development')

with flask_app.app_context():
    app = create_fastapi_app()
    client = TestClient(app)
    
    tests = [
        {
            "nombre": "LOGIN válido con admin@boodfood.com / admin123",
            "email": "admin@boodfood.com",
            "password": "admin123",
            "esperado_status": 200
        },
        {
            "nombre": "LOGIN con credenciales incorrectas",
            "email": "admin@boodfood.com",
            "password": "wrongpass",
            "esperado_status": 401
        },
        {
            "nombre": "REGISTRO de nuevo usuario",
            "email": "test@example.com",
            "password": "test123",
            "nombre": "Test",
            "apellido": "User",
            "telefono": "1234567890",
            "direccion": "Calle 123",
            "register": True,
            "esperado_status": 201
        },
    ]
    
    for test in tests:
        print(f"\nTest: {test['nombre']}")
        print("-" * 70)
        
        try:
            if test.get('register'):
                response = client.post(
                    "/api/v1/auth/register",
                    json={
                        "email": test["email"],
                        "password": test["password"],
                        "nombre": test["nombre"],
                        "apellido": test["apellido"],
                        "telefono": test["telefono"],
                        "direccion": test["direccion"]
                    }
                )
            else:
                response = client.post(
                    "/api/v1/auth/login",
                    json={"email": test["email"], "password": test["password"]}
                )
            
            print(f"Status: {response.status_code} (esperado: {test['esperado_status']})")
            
            if response.status_code == test['esperado_status']:
                print(f"OK - EXITOSO")
            else:
                print(f"ERROR - Status inesperado")
            
            try:
                data = response.json()
                print(f"Response: {json.dumps(data, indent=2, ensure_ascii=False)[:200]}...")
            except:
                print(f"Response: {response.text[:200]}...")
                
        except Exception as e:
            print(f"ERROR en request: {e}")
            import traceback
            traceback.print_exc()

print("\n" + "=" * 70)
print("Tests completados")
print("=" * 70)
