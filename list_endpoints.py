#!/usr/bin/env python
"""
Script para listar todos los endpoints REST de la aplicación
"""
import sys
sys.path.insert(0, '.')

from app import create_app

def list_endpoints():
    """Listar todos los endpoints registrados"""
    app = create_app()
    
    print('\n' + '='*90)
    print('ENDPOINTS REST COMPLETADOS - BOODFOOD')
    print('='*90 + '\n')
    
    # Recopilar endpoints
    endpoints = []
    for rule in app.url_map.iter_rules():
        if 'api' in rule.rule:
            methods = ','.join(sorted([m for m in rule.methods if m not in ['HEAD', 'OPTIONS']]))
            endpoints.append({
                'rule': rule.rule,
                'methods': methods,
                'endpoint': rule.endpoint
            })
    
    # Agrupar por tabla/blueprint
    by_prefix = {}
    for ep in endpoints:
        # Extraer prefijo (ej: 'usuarios' de '/api/usuarios')
        parts = ep['rule'].split('/')[2:]  # Skip '/api'
        if parts:
            prefix = parts[0] if not parts[0].startswith('<') else parts[0] if len(parts) > 1 else 'mixed'
            if prefix not in by_prefix:
                by_prefix[prefix] = []
            by_prefix[prefix].append(ep)
    
    # Mostrar por grupo
    total = 0
    for prefix in sorted(by_prefix.keys()):
        group = by_prefix[prefix]
        print(f'\n[{prefix.upper()}]')
        print('-' * 90)
        for ep in sorted(group, key=lambda x: x['rule']):
            print(f'  {ep["methods"]:25} {ep["rule"]}')
            total += 1
    
    print('\n' + '='*90)
    print(f'Total de endpoints: {total}')
    print('='*90 + '\n')
    
    # Estadísticas
    method_counts = {}
    for ep in endpoints:
        for method in ep['methods'].split(','):
            method_counts[method] = method_counts.get(method, 0) + 1
    
    print('Estadisticas:')
    for method in sorted(method_counts.keys()):
        print(f'  {method}: {method_counts[method]} endpoints')
    print()

if __name__ == '__main__':
    try:
        list_endpoints()
    except Exception as e:
        print(f'Error: {e}')
        import traceback
        traceback.print_exc()
