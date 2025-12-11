#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Generador de archivos para ChartDB.io
Exporta el esquema de BD en formatos soportados
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from models import db
from sqlalchemy import inspect
import json

app = create_app('development')

with app.app_context():
    inspector = inspect(db.engine)
    tables = inspector.get_table_names()
    
    # ===== GENERAR SQL DDL =====
    sql_ddl = "-- Esquema de Base de Datos - BoodFood\n"
    sql_ddl += "-- Generado automáticamente para ChartDB.io\n\n"
    
    for table in sorted(tables):
        columns = inspector.get_columns(table)
        fk = inspector.get_foreign_keys(table)
        pk = inspector.get_pk_constraint(table)
        
        # CREATE TABLE
        sql_ddl += f"CREATE TABLE {table} (\n"
        
        # Columnas
        col_defs = []
        for col in columns:
            col_type = str(col['type'])
            nullable = "NULL" if col['nullable'] else "NOT NULL"
            col_defs.append(f"  {col['name']} {col_type} {nullable}")
        
        # Primary Key
        if pk['constrained_columns']:
            pk_cols = ', '.join(pk['constrained_columns'])
            col_defs.append(f"  PRIMARY KEY ({pk_cols})")
        
        # Foreign Keys
        for fk_info in fk:
            local_cols = ', '.join(fk_info['constrained_columns'])
            ref_table = fk_info['referred_table']
            ref_cols = ', '.join(fk_info['referred_columns'])
            col_defs.append(f"  FOREIGN KEY ({local_cols}) REFERENCES {ref_table}({ref_cols})")
        
        sql_ddl += ",\n".join(col_defs) + "\n);\n\n"
    
    # Guardar SQL
    with open('database_schema.sql', 'w', encoding='utf-8') as f:
        f.write(sql_ddl)
    
    print("✓ Archivo SQL generado: database_schema.sql")
    
    # ===== GENERAR JSON para ChartDB =====
    chartdb_json = {
        "tables": [],
        "relationships": [],
        "version": 1
    }
    
    for table in sorted(tables):
        columns = inspector.get_columns(table)
        pk = inspector.get_pk_constraint(table)
        
        table_obj = {
            "name": table,
            "columns": []
        }
        
        for col in columns:
            col_type = str(col['type']).lower()
            is_pk = col['name'] in pk.get('constrained_columns', [])
            
            column_obj = {
                "name": col['name'],
                "type": col_type,
                "nullable": col['nullable'],
                "pk": is_pk
            }
            table_obj['columns'].append(column_obj)
        
        chartdb_json['tables'].append(table_obj)
    
    # Agregar relaciones
    for table in sorted(tables):
        fk = inspector.get_foreign_keys(table)
        for fk_info in fk:
            relation = {
                "from": {
                    "table": table,
                    "column": fk_info['constrained_columns'][0]
                },
                "to": {
                    "table": fk_info['referred_table'],
                    "column": fk_info['referred_columns'][0]
                }
            }
            chartdb_json['relationships'].append(relation)
    
    # Guardar JSON
    with open('database_schema.json', 'w', encoding='utf-8') as f:
        json.dump(chartdb_json, f, indent=2, ensure_ascii=False)
    
    print("✓ Archivo JSON generado: database_schema.json")
    
    # ===== IMPRIMIR INSTRUCCIONES =====
    print("\n" + "=" * 80)
    print("COMO IMPORTAR A CHARTDB.IO")
    print("=" * 80)
    print("""
1. Ve a https://app.chartdb.io/
2. Haz click en "New Diagram" o "Import"
3. Opcion A - Importar SQL:
   - Copia el contenido de 'database_schema.sql'
   - En ChartDB, ve a: Tools -> Import SQL
   - Pega el SQL y haz click en "Import"

4. Opcion B - Importar JSON:
   - Descarga el archivo 'database_schema.json'
   - En ChartDB, ve a: File -> Import -> Choose File
   - Selecciona 'database_schema.json'

5. ChartDB dibujara automaticamente el diagrama ER con todas las relaciones

ARCHIVOS GENERADOS:
- database_schema.sql (SQL DDL)
- database_schema.json (JSON para ChartDB)
""")
    
    print("=" * 80)
    print(f"Total de tablas: {len(tables)}")
    print(f"Tablas: {', '.join(sorted(tables))}")
    print("=" * 80)
