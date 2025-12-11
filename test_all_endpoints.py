#!/usr/bin/env python
"""
Script de testing para validar todos los endpoints REST
Verifica que cada endpoint está funcionando correctamente
"""
import requests
import json
from datetime import datetime, timedelta
import sys

# Configuración
BASE_URL = "http://localhost:5000/api"
TIMEOUT = 15  # Aumentado para conexiones lentas

# Colores para terminal
class Colors:
    OK = '\033[92m'  # Verde
    FAIL = '\033[91m'  # Rojo
    INFO = '\033[94m'  # Azul
    WARN = '\033[93m'  # Amarillo
    RESET = '\033[0m'

def print_status(test_name, success, message=""):
    """Imprimir resultado del test"""
    status = f"{Colors.OK}✓{Colors.RESET}" if success else f"{Colors.FAIL}✗{Colors.RESET}"
    msg = f" - {message}" if message else ""
    print(f"  {status} {test_name}{msg}")
    return success

def test_endpoint(method, endpoint, data=None, expected_status=None):
    """Probar un endpoint específico"""
    url = f"{BASE_URL}{endpoint}"
    
    try:
        if method == "GET":
            response = requests.get(url, timeout=TIMEOUT)
        elif method == "POST":
            response = requests.post(url, json=data, timeout=TIMEOUT)
        elif method == "PUT":
            response = requests.put(url, json=data, timeout=TIMEOUT)
        elif method == "DELETE":
            response = requests.delete(url, timeout=TIMEOUT)
        else:
            return False, f"Método {method} no soportado"
        
        # Validar status
        if expected_status and response.status_code not in expected_status:
            return False, f"Status {response.status_code} (esperado {expected_status})"
        
        # Validar JSON
        if response.status_code < 400:
            try:
                response.json()
            except:
                return False, "Respuesta no es JSON válida"
        
        return True, f"Status {response.status_code}"
    
    except requests.exceptions.ConnectionError:
        return False, "No hay conexión (¿servidor ejecutando?)"
    except requests.exceptions.Timeout:
        return False, "Timeout"
    except Exception as e:
        return False, str(e)

def test_group(group_name, tests):
    """Ejecutar grupo de tests"""
    print(f"\n{Colors.INFO}[{group_name}]{Colors.RESET}")
    print("-" * 60)
    
    passed = 0
    failed = 0
    
    for test_name, method, endpoint, data, expected_status in tests:
        success, message = test_endpoint(method, endpoint, data, expected_status)
        if print_status(test_name, success, message):
            passed += 1
        else:
            failed += 1
    
    return passed, failed

def main():
    """Ejecutar todos los tests"""
    print("\n" + "="*60)
    print("TESTING ENDPOINTS REST - BoodFood")
    print("="*60)
    
    total_passed = 0
    total_failed = 0
    
    # Test 1: USUARIOS
    tests_usuarios = [
        ("GET /usuarios", "GET", "/usuarios", None, [200]),
    ]
    p, f = test_group("USUARIOS", tests_usuarios)
    total_passed += p
    total_failed += f
    
    # Test 2: CATEGORIAS
    tests_categorias = [
        ("GET /categorias", "GET", "/categorias", None, [200]),
    ]
    p, f = test_group("CATEGORIAS", tests_categorias)
    total_passed += p
    total_failed += f
    
    # Test 3: MENU ITEMS
    tests_menu = [
        ("GET /menu-items", "GET", "/menu-items", None, [200]),
    ]
    p, f = test_group("MENU ITEMS", tests_menu)
    total_passed += p
    total_failed += f
    
    # Test 4: MESAS
    tests_mesas = [
        ("GET /mesas", "GET", "/mesas", None, [200]),
    ]
    p, f = test_group("MESAS", tests_mesas)
    total_passed += p
    total_failed += f
    
    # Test 5: MESEROS
    tests_meseros = [
        ("GET /meseros", "GET", "/meseros", None, [200]),
    ]
    p, f = test_group("MESEROS", tests_meseros)
    total_passed += p
    total_failed += f
    
    # Test 6: SERVICIOS
    tests_servicios = [
        ("GET /servicios", "GET", "/servicios", None, [200]),
    ]
    p, f = test_group("SERVICIOS", tests_servicios)
    total_passed += p
    total_failed += f
    
    # Test 7: RESERVAS
    tests_reservas = [
        ("GET /reservas", "GET", "/reservas", None, [200]),
    ]
    p, f = test_group("RESERVAS", tests_reservas)
    total_passed += p
    total_failed += f
    
    # Test 8: PEDIDOS
    tests_pedidos = [
        ("GET /pedidos", "GET", "/pedidos", None, [200]),
    ]
    p, f = test_group("PEDIDOS", tests_pedidos)
    total_passed += p
    total_failed += f
    
    # Test 9: INVENTARIO
    tests_inventario = [
        ("GET /inventario", "GET", "/inventario", None, [200]),
    ]
    p, f = test_group("INVENTARIO", tests_inventario)
    total_passed += p
    total_failed += f
    
    # Test 10: INVENTARIO MOVIMIENTOS
    tests_inv_mov = [
        ("GET /inventario-movimientos", "GET", "/inventario-movimientos", None, [200]),
    ]
    p, f = test_group("INVENTARIO MOVIMIENTOS", tests_inv_mov)
    total_passed += p
    total_failed += f
    
    # Test 11: RECETAS
    tests_recetas = [
        ("GET /recetas", "GET", "/recetas", None, [200]),
    ]
    p, f = test_group("RECETAS", tests_recetas)
    total_passed += p
    total_failed += f
    
    # Test 12: PISCINA
    tests_piscina = [
        ("GET /piscina/productos", "GET", "/piscina/productos", None, [200]),
        ("GET /piscina/servicios", "GET", "/piscina/servicios", None, [200]),
    ]
    p, f = test_group("PISCINA", tests_piscina)
    total_passed += p
    total_failed += f
    
    # Resumen
    print("\n" + "="*60)
    print(f"Resultados: {Colors.OK}{total_passed} pasados{Colors.RESET}, {Colors.FAIL}{total_failed} fallidos{Colors.RESET}")
    print("="*60 + "\n")
    
    if total_failed > 0:
        print(f"{Colors.FAIL}FALLOS DETECTADOS - Por favor revisar los errores arriba{Colors.RESET}\n")
        sys.exit(1)
    else:
        print(f"{Colors.OK}TODOS LOS TESTS PASARON - Sistema OK{Colors.RESET}\n")
        sys.exit(0)

if __name__ == '__main__':
    main()
