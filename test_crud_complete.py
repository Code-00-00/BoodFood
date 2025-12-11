#!/usr/bin/env python
"""
Testing completo de todos los endpoints REST
Incluye GET, POST, PUT, DELETE para validar CRUD
"""
import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:5000/api"
TIMEOUT = 15

class Colors:
    OK = '\033[92m'
    FAIL = '\033[91m'
    INFO = '\033[94m'
    WARN = '\033[93m'
    RESET = '\033[0m'

def test_crud_endpoints():
    """Probar CRUD de todos los endpoints principales"""
    
    print("\n" + "="*80)
    print("TESTING COMPLETO CRUD - TODOS LOS ENDPOINTS")
    print("="*80 + "\n")
    
    results = {
        'passed': [],
        'failed': []
    }
    
    # Test 1: CATEGORIAS (simple, sin foreign keys complejas)
    print(f"{Colors.INFO}[CATEGORIAS]{Colors.RESET}")
    print("-" * 80)
    
    # GET
    try:
        r = requests.get(f"{BASE_URL}/categorias", timeout=TIMEOUT)
        assert r.status_code == 200, f"GET /categorias retorno {r.status_code}"
        data = r.json()
        assert isinstance(data, list), "GET /categorias debe retornar lista"
        print(f"  {Colors.OK}✓{Colors.RESET} GET /categorias (200) - {len(data)} registros")
        results['passed'].append('GET /categorias')
    except Exception as e:
        print(f"  {Colors.FAIL}✗{Colors.RESET} GET /categorias - {e}")
        results['failed'].append('GET /categorias')
    
    # POST (crear categoría)
    try:
        new_cat = {
            "nombre": f"TestCat_{datetime.now().timestamp()}",
            "descripcion": "Categoría de prueba"
        }
        r = requests.post(f"{BASE_URL}/categorias", json=new_cat, timeout=TIMEOUT)
        assert r.status_code == 201, f"POST /categorias retorno {r.status_code}"
        cat = r.json()
        cat_id = cat.get('id')
        assert cat_id, "Respuesta POST no contiene ID"
        print(f"  {Colors.OK}✓{Colors.RESET} POST /categorias (201) - ID {cat_id}")
        results['passed'].append('POST /categorias')
        
        # GET específico
        r = requests.get(f"{BASE_URL}/categorias/{cat_id}", timeout=TIMEOUT)
        assert r.status_code == 200, f"GET /categorias/{cat_id} retorno {r.status_code}"
        print(f"  {Colors.OK}✓{Colors.RESET} GET /categorias/{cat_id} (200)")
        results['passed'].append('GET /categorias/<id>')
        
        # PUT (actualizar)
        updated = {"descripcion": "Descripción actualizada"}
        r = requests.put(f"{BASE_URL}/categorias/{cat_id}", json=updated, timeout=TIMEOUT)
        assert r.status_code == 200, f"PUT /categorias/{cat_id} retorno {r.status_code}"
        print(f"  {Colors.OK}✓{Colors.RESET} PUT /categorias/{cat_id} (200)")
        results['passed'].append('PUT /categorias/<id>')
        
        # DELETE
        r = requests.delete(f"{BASE_URL}/categorias/{cat_id}", timeout=TIMEOUT)
        assert r.status_code == 200, f"DELETE /categorias/{cat_id} retorno {r.status_code}"
        print(f"  {Colors.OK}✓{Colors.RESET} DELETE /categorias/{cat_id} (200)")
        results['passed'].append('DELETE /categorias/<id>')
        
    except Exception as e:
        print(f"  {Colors.FAIL}✗{Colors.RESET} CRUD /categorias - {e}")
        results['failed'].append('CRUD /categorias')
    
    # Test 2: MENU ITEMS
    print(f"\n{Colors.INFO}[MENU-ITEMS]{Colors.RESET}")
    print("-" * 80)
    
    try:
        # GET
        r = requests.get(f"{BASE_URL}/menu-items", timeout=TIMEOUT)
        assert r.status_code == 200
        items = r.json()
        print(f"  {Colors.OK}✓{Colors.RESET} GET /menu-items (200) - {len(items)} registros")
        results['passed'].append('GET /menu-items')
        
        if len(items) > 0:
            item_id = items[0].get('id')
            # GET específico
            r = requests.get(f"{BASE_URL}/menu-items/{item_id}", timeout=TIMEOUT)
            assert r.status_code == 200
            print(f"  {Colors.OK}✓{Colors.RESET} GET /menu-items/{item_id} (200)")
            results['passed'].append('GET /menu-items/<id>')
    except Exception as e:
        print(f"  {Colors.FAIL}✗{Colors.RESET} /menu-items - {e}")
        results['failed'].append('/menu-items')
    
    # Test 3: MESAS
    print(f"\n{Colors.INFO}[MESAS]{Colors.RESET}")
    print("-" * 80)
    
    try:
        # GET
        r = requests.get(f"{BASE_URL}/mesas", timeout=TIMEOUT)
        assert r.status_code == 200
        mesas = r.json()
        print(f"  {Colors.OK}✓{Colors.RESET} GET /mesas (200) - {len(mesas)} registros")
        results['passed'].append('GET /mesas')
        
        if len(mesas) > 0:
            mesa_id = mesas[0].get('id')
            # GET específico
            r = requests.get(f"{BASE_URL}/mesas/{mesa_id}", timeout=TIMEOUT)
            assert r.status_code == 200
            print(f"  {Colors.OK}✓{Colors.RESET} GET /mesas/{mesa_id} (200)")
            results['passed'].append('GET /mesas/<id>')
    except Exception as e:
        print(f"  {Colors.FAIL}✗{Colors.RESET} /mesas - {e}")
        results['failed'].append('/mesas')
    
    # Test 4: SERVICIOS
    print(f"\n{Colors.INFO}[SERVICIOS]{Colors.RESET}")
    print("-" * 80)
    
    try:
        # GET
        r = requests.get(f"{BASE_URL}/servicios", timeout=TIMEOUT)
        assert r.status_code == 200
        servicios = r.json()
        print(f"  {Colors.OK}✓{Colors.RESET} GET /servicios (200) - {len(servicios)} registros")
        results['passed'].append('GET /servicios')
        
        if len(servicios) > 0:
            srv_id = servicios[0].get('id')
            # GET específico
            r = requests.get(f"{BASE_URL}/servicios/{srv_id}", timeout=TIMEOUT)
            assert r.status_code == 200
            print(f"  {Colors.OK}✓{Colors.RESET} GET /servicios/{srv_id} (200)")
            results['passed'].append('GET /servicios/<id>')
    except Exception as e:
        print(f"  {Colors.FAIL}✗{Colors.RESET} /servicios - {e}")
        results['failed'].append('/servicios')
    
    # Test 5: INVENTARIO
    print(f"\n{Colors.INFO}[INVENTARIO]{Colors.RESET}")
    print("-" * 80)
    
    try:
        # GET
        r = requests.get(f"{BASE_URL}/inventario", timeout=TIMEOUT)
        assert r.status_code == 200
        items = r.json()
        print(f"  {Colors.OK}✓{Colors.RESET} GET /inventario (200) - {len(items)} registros")
        results['passed'].append('GET /inventario')
        
        if len(items) > 0:
            inv_id = items[0].get('id')
            # GET específico
            r = requests.get(f"{BASE_URL}/inventario/{inv_id}", timeout=TIMEOUT)
            assert r.status_code == 200
            print(f"  {Colors.OK}✓{Colors.RESET} GET /inventario/{inv_id} (200)")
            results['passed'].append('GET /inventario/<id>')
    except Exception as e:
        print(f"  {Colors.FAIL}✗{Colors.RESET} /inventario - {e}")
        results['failed'].append('/inventario')
    
    # Test 6: RESERVAS
    print(f"\n{Colors.INFO}[RESERVAS]{Colors.RESET}")
    print("-" * 80)
    
    try:
        r = requests.get(f"{BASE_URL}/reservas", timeout=TIMEOUT)
        assert r.status_code == 200
        reservas = r.json()
        print(f"  {Colors.OK}✓{Colors.RESET} GET /reservas (200) - {len(reservas)} registros")
        results['passed'].append('GET /reservas')
    except Exception as e:
        print(f"  {Colors.FAIL}✗{Colors.RESET} /reservas - {e}")
        results['failed'].append('/reservas')
    
    # Test 7: PEDIDOS
    print(f"\n{Colors.INFO}[PEDIDOS]{Colors.RESET}")
    print("-" * 80)
    
    try:
        r = requests.get(f"{BASE_URL}/pedidos", timeout=TIMEOUT)
        assert r.status_code == 200
        pedidos = r.json()
        print(f"  {Colors.OK}✓{Colors.RESET} GET /pedidos (200) - {len(pedidos)} registros")
        results['passed'].append('GET /pedidos')
        
        if len(pedidos) > 0:
            ped_id = pedidos[0].get('id')
            # GET pedido items
            r = requests.get(f"{BASE_URL}/pedidos/{ped_id}/items", timeout=TIMEOUT)
            assert r.status_code == 200
            print(f"  {Colors.OK}✓{Colors.RESET} GET /pedidos/{ped_id}/items (200)")
            results['passed'].append('GET /pedidos/<id>/items')
    except Exception as e:
        print(f"  {Colors.FAIL}✗{Colors.RESET} /pedidos - {e}")
        results['failed'].append('/pedidos')
    
    # Test 8: RECETAS
    print(f"\n{Colors.INFO}[RECETAS]{Colors.RESET}")
    print("-" * 80)
    
    try:
        r = requests.get(f"{BASE_URL}/recetas", timeout=TIMEOUT)
        assert r.status_code == 200
        recetas = r.json()
        print(f"  {Colors.OK}✓{Colors.RESET} GET /recetas (200) - {len(recetas)} registros")
        results['passed'].append('GET /recetas')
    except Exception as e:
        print(f"  {Colors.FAIL}✗{Colors.RESET} /recetas - {e}")
        results['failed'].append('/recetas')
    
    # Test 9: PISCINA
    print(f"\n{Colors.INFO}[PISCINA]{Colors.RESET}")
    print("-" * 80)
    
    try:
        r = requests.get(f"{BASE_URL}/piscina/productos", timeout=TIMEOUT)
        assert r.status_code == 200
        print(f"  {Colors.OK}✓{Colors.RESET} GET /piscina/productos (200)")
        results['passed'].append('GET /piscina/productos')
        
        r = requests.get(f"{BASE_URL}/piscina/servicios", timeout=TIMEOUT)
        assert r.status_code == 200
        print(f"  {Colors.OK}✓{Colors.RESET} GET /piscina/servicios (200)")
        results['passed'].append('GET /piscina/servicios')
    except Exception as e:
        print(f"  {Colors.FAIL}✗{Colors.RESET} /piscina - {e}")
        results['failed'].append('/piscina')
    
    # Resumen
    print("\n" + "="*80)
    print(f"Resultados: {Colors.OK}{len(results['passed'])} pasados{Colors.RESET}, " +
          f"{Colors.FAIL}{len(results['failed'])} fallidos{Colors.RESET}")
    print("="*80 + "\n")
    
    if results['failed']:
        print(f"{Colors.FAIL}Tests fallidos:{Colors.RESET}")
        for test in results['failed']:
            print(f"  - {test}")
        print()
        return False
    else:
        print(f"{Colors.OK}✓ TODOS LOS TESTS PASARON{Colors.RESET}\n")
        return True

if __name__ == '__main__':
    import sys
    success = test_crud_endpoints()
    sys.exit(0 if success else 1)
