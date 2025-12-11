#!/usr/bin/env python
"""
Diagnóstico completo de tablas en la BD vs modelos Python
Identifica tablas huérfanas que pueden eliminarse
"""
import sys
sys.path.insert(0, '/'.join(__file__.split('\\')[:-2]))

from sqlalchemy import create_engine, inspect, text
from config import Config
from models import db

# Crear engine
engine = create_engine(Config.SQLALCHEMY_DATABASE_URI)

# Obtener inspector
inspector = inspect(engine)

# Obtener todas las tablas en la BD
tablas_bd = set(inspector.get_table_names())
print(f"✅ Tablas en la BD: {len(tablas_bd)}")
for tabla in sorted(tablas_bd):
    print(f"  - {tabla}")

print("\n" + "="*60 + "\n")

# Obtener modelos definidos en Python
from models import (
    Usuario, Mesa, Mesero, Categoria, MenuItem, Servicio, 
    Reserva, Pedido, PedidoItem, Inventario, InventarioMovimiento, Receta
)

modelos = [Usuario, Mesa, Mesero, Categoria, MenuItem, Servicio, 
           Reserva, Pedido, PedidoItem, Inventario, InventarioMovimiento, Receta]
tablas_python = {modelo.__tablename__ for modelo in modelos}

print(f"✅ Tablas definidas en modelos Python: {len(tablas_python)}")
for tabla in sorted(tablas_python):
    print(f"  - {tabla}")

print("\n" + "="*60 + "\n")

# Tablas huérfanas (existen en BD pero no en Python)
tablas_huerfanas = tablas_bd - tablas_python
if tablas_huerfanas:
    print(f"⚠️  TABLAS HUÉRFANAS (en BD pero no en Python): {len(tablas_huerfanas)}")
    for tabla in sorted(tablas_huerfanas):
        # Contar registros
        try:
            with engine.connect() as conn:
                result = conn.execute(text(f"SELECT COUNT(*) as cnt FROM `{tabla}`"))
                count = result.scalar()
                print(f"  - {tabla} ({count} registros)")
        except Exception as e:
            print(f"  - {tabla} (error al contar: {e})")
else:
    print("✅ No hay tablas huérfanas")

print("\n" + "="*60 + "\n")

# Tablas sin FK salientes o entrantes (candidatas a eliminar)
print("📊 ANÁLISIS DE RELACIONES FK:\n")

for tabla in sorted(tablas_bd):
    if tabla.startswith('sqlite_'):
        continue
    
    # FK salientes (columnas que referencian otras tablas)
    fks_salientes = inspector.get_foreign_keys(tabla)
    
    # FK entrantes (otras tablas que referencian esta)
    fks_entrantes = []
    for otra_tabla in tablas_bd:
        if otra_tabla == tabla or otra_tabla.startswith('sqlite_'):
            continue
        for fk in inspector.get_foreign_keys(otra_tabla):
            if fk['referred_table'] == tabla:
                fks_entrantes.append((otra_tabla, fk['referred_columns']))
    
    print(f"Tabla: {tabla}")
    if fks_salientes:
        print(f"  ↳ FK Salientes: {len(fks_salientes)}")
        for fk in fks_salientes:
            print(f"    - {fk['constrained_columns']} → {fk['referred_table']}")
    else:
        print(f"  ↳ FK Salientes: NINGUNA")
    
    if fks_entrantes:
        print(f"  ↳ FK Entrantes: {len(fks_entrantes)}")
        for tabla_ref, cols in fks_entrantes:
            print(f"    - {tabla_ref} → {cols}")
    else:
        print(f"  ↳ FK Entrantes: NINGUNA")
    
    print()

print("\n" + "="*60 + "\n")

# Resumen de candidatas a eliminar
print("🗑️  TABLAS CANDIDATAS PARA ELIMINAR:\n")
print("Criterio: Tabla huérfana (no en modelos Python) O sin FK y sin uso en código\n")

# Primero, todas las huérfanas
print("Definitivamente seguras de eliminar (huérfanas):")
for tabla in sorted(tablas_huerfanas):
    print(f"  ✓ {tabla}")

print("\nPosiblemente seguras (sin FK, revisar uso en código):")
for tabla in sorted(tablas_bd):
    if tabla in tablas_huerfanas or tabla.startswith('sqlite_'):
        continue
    
    fks_salientes = inspector.get_foreign_keys(tabla)
    fks_entrantes = []
    for otra_tabla in tablas_bd:
        if otra_tabla == tabla or otra_tabla.startswith('sqlite_'):
            continue
        for fk in inspector.get_foreign_keys(otra_tabla):
            if fk['referred_table'] == tabla:
                fks_entrantes.append(otra_tabla)
    
    # Si no tiene FK salientes ni entrantes, es candidata
    if not fks_salientes and not fks_entrantes:
        print(f"  ? {tabla}")
