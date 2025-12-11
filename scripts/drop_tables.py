"""
Script seguro para borrar tablas de la base de datos del proyecto.
Uso previsto:
 - Edita `tables_to_drop.json` con los nombres exactos de las tablas que quieres eliminar.
 - Haz un respaldo antes de ejecutar (ver `backup_and_drop_instructions.txt`).
 - Ejecuta: `python scripts\drop_tables.py` desde la raíz del proyecto (PowerShell).

El script usa la fábrica de Flask (`create_app`) y la extensión SQLAlchemy del proyecto
para ejecutar comandos DROP TABLE IF EXISTS. NO EJECUTA nada sin confirmación.
"""

import json
import os
import sys
from getpass import getpass

# Importar la fábrica de la app y la instancia de db
try:
    from app import create_app
    from models import db
except Exception as e:
    print("Error importando la app o db. Asegúrate de ejecutar desde la raíz del proyecto:")
    print(str(e))
    sys.exit(1)

ROOT = os.path.dirname(os.path.dirname(__file__))
TABLES_FILE = os.path.join(ROOT, 'scripts', 'tables_to_drop.json')

if not os.path.exists(TABLES_FILE):
    print(f"Archivo de tablas a borrar no encontrado: {TABLES_FILE}")
    print("Crea y edita scripts/tables_to_drop.json con una lista JSON de nombres de tablas.")
    sys.exit(1)

with open(TABLES_FILE, 'r', encoding='utf-8') as f:
    data = json.load(f)

tables = data.get('tables', [])
if not tables:
    print('La lista de tablas está vacía. Edita scripts/tables_to_drop.json y añade nombres.')
    sys.exit(0)

print('Tablas a borrar (leer desde scripts/tables_to_drop.json):')
for t in tables:
    print(' -', t)

confirm = input('\n¿Estás SEGURO que quieres borrar estas tablas en la base de datos configurada en `config.py`? (type YES to proceed): ')
if confirm != 'YES':
    print('Operación cancelada por el usuario. No se ha borrado nada.')
    sys.exit(0)

app = create_app()
with app.app_context():
    engine = db.engine
    with engine.connect() as conn:
        trans = conn.begin()
        try:
            for t in tables:
                sql = f"DROP TABLE IF EXISTS `{t}`;"
                print('Ejecutando:', sql)
                conn.execute(sql)
            trans.commit()
            print('\nBorrado completado. Revisa tu base de datos.')
        except Exception as e:
            trans.rollback()
            print('Error durante el borrado. Se hizo rollback. Mensaje:', e)
            sys.exit(1)

print('Fin.')
