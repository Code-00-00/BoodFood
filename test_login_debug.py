#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script para debuggear el error de login
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi.testclient import TestClient
from fastapi_app import create_fastapi_app
from app import create_app as create_flask_app
import traceback

# Crear contexto de Flask
flask_app = create_flask_app('development')

with flask_app.app_context():
    app = create_fastapi_app()
    client = TestClient(app)
    
    print("=" * 60)
    print("🔐 TEST DE LOGIN - FASTAPI")
    print("=" * 60)
    
    # Test 1: Login con credenciales válidas
    print("\n1️⃣ Probando login con admin@boodfood.com")
    try:
        response = client.post(
            "/api/v1/auth/login",
            json={"email": "admin@boodfood.com", "password": "admin123"}
        )
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"❌ Error: {e}")
        traceback.print_exc()
    
    # Test 2: Intenta sin contraseña válida
    print("\n2️⃣ Probando login sin contraseña correcta")
    try:
        response = client.post(
            "/api/v1/auth/login",
            json={"email": "admin@boodfood.com", "password": "wrongpass"}
        )
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"❌ Error: {e}")
        traceback.print_exc()
    
    # Test 3: Intenta con usuario que no existe
    print("\n3️⃣ Probando login con usuario inexistente")
    try:
        response = client.post(
            "/api/v1/auth/login",
            json={"email": "noexiste@gmail.com", "password": "password"}
        )
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"❌ Error: {e}")
        traceback.print_exc()

print("\n" + "=" * 60)
print("✅ Test completado")
print("=" * 60)
