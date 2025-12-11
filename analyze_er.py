#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Analizador de Entidad-Relación automático
Lee la BD y genera un diagrama ER
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from models import db
from sqlalchemy import inspect
from sqlalchemy.orm import RelationshipProperty

app = create_app('development')

with app.app_context():
    print("=" * 100)
    print("ANALISIS DE ENTIDAD-RELACION")
    print("=" * 100)
    
    # Obtener inspector de SQLAlchemy
    inspector = inspect(db.engine)
    tables = inspector.get_table_names()
    
    print(f"\nTablas encontradas: {len(tables)}")
    print(f"Tablas: {', '.join(sorted(tables))}\n")
    
    # Mapear todas las relaciones
    all_relations = {}
    table_columns = {}
    
    for table in sorted(tables):
        columns = inspector.get_columns(table)
        fk = inspector.get_foreign_keys(table)
        pk = inspector.get_pk_constraint(table)
        
        table_columns[table] = {
            'columns': columns,
            'foreign_keys': fk,
            'primary_key': pk
        }
    
    print("=" * 100)
    print("DETALLE DE TABLAS Y RELACIONES")
    print("=" * 100)
    
    for table in sorted(tables):
        data = table_columns[table]
        print(f"\nTabla: {table}")
        print("-" * 100)
        
        # Columnas
        print("Columnas:")
        for col in data['columns']:
            nullable = "NULLABLE" if col['nullable'] else "NOT NULL"
            print(f"  - {col['name']:30} {str(col['type']):20} {nullable}")
        
        # Clave primaria
        if data['primary_key']['constrained_columns']:
            pk_cols = ', '.join(data['primary_key']['constrained_columns'])
            print(f"\nPrimary Key: {pk_cols}")
        
        # Claves foráneas (relaciones salientes)
        if data['foreign_keys']:
            print(f"\nRelaciones (Foreign Keys):")
            for fk in data['foreign_keys']:
                local_cols = ', '.join(fk['constrained_columns'])
                referred_table = fk['referred_table']
                referred_cols = ', '.join(fk['referred_columns'])
                print(f"  -> {local_cols} -> {referred_table}.{referred_cols}")
    
    print("\n" + "=" * 100)
    print("DIAGRAMA DE RELACIONES")
    print("=" * 100)
    print()
    
    # Generar diagrama
    relations_found = []
    for table in sorted(tables):
        data = table_columns[table]
        for fk in data['foreign_keys']:
            local_cols = ', '.join(fk['constrained_columns'])
            referred_table = fk['referred_table']
            referred_cols = ', '.join(fk['referred_columns'])
            relations_found.append(f"{table}({local_cols}) -> {referred_table}({referred_cols})")
    
    if relations_found:
        for i, rel in enumerate(relations_found, 1):
            print(f"{i}. {rel}")
    else:
        print("No se encontraron relaciones de clave foránea")
    
    print("\n" + "=" * 100)
    print("TABLA DE RELACIONES (Matriz)")
    print("=" * 100)
    print()
    
    # Crear matriz de relaciones
    print(f"{'Tabla 1':<30} {'Relacion':<10} {'Tabla 2':<30} {'Tipo':<15}")
    print("-" * 85)
    
    for table in sorted(tables):
        data = table_columns[table]
        for fk in data['foreign_keys']:
            local_cols = ', '.join(fk['constrained_columns'])
            referred_table = fk['referred_table']
            print(f"{table:<30} 1:N --> {referred_table:<30} Foreign Key")
    
    print("\n" + "=" * 100)
    print("ANALISIS DE RELACIONES FALTANTES")
    print("=" * 100)
    print()
    
    # Tablas sin relaciones
    tables_with_relations = set()
    for table in tables:
        data = table_columns[table]
        if data['foreign_keys']:
            tables_with_relations.add(table)
        
        # También revisar si otros la referencian
        for other_table in tables:
            other_data = table_columns[other_table]
            for fk in other_data['foreign_keys']:
                if fk['referred_table'] == table:
                    tables_with_relations.add(table)
    
    tables_without_relations = set(tables) - tables_with_relations
    
    if tables_without_relations:
        print(f"Tablas SIN relaciones: {', '.join(sorted(tables_without_relations))}")
        print("\nDetalle:")
        for table in sorted(tables_without_relations):
            print(f"\n  {table}:")
            print(f"    - No tiene Foreign Keys salientes")
            print(f"    - No es referenciada por otras tablas")
            print(f"    - Es una tabla INDEPENDIENTE o referencia valores atomicos")
    else:
        print("Todas las tablas tienen al menos una relacion")
    
    print("\n" + "=" * 100)
    print("ANALISIS COMPLETADO")
    print("=" * 100)
