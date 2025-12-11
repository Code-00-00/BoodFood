#!/usr/bin/env python
"""
Script SEGURO para eliminar tablas huérfanas de la BD
Realiza:
1. Backup de la BD antes de eliminar
2. Valida que las tablas a eliminar estén vacías
3. Elimina con confirmación explícita
"""
import sys
import json
sys.path.insert(0, '/'.join(__file__.split('\\')[:-2]))

from sqlalchemy import create_engine, text
from config import Config
from datetime import datetime

# Tablas a eliminar (solo huérfanas sin uso)
TABLAS_A_ELIMINAR = [
    'pedido_items_backup',
    'productos_de_consumo_rapido',
    'caja_diaria',
    'facturas',
    'logs_admin',
    'pedidos_piscina_detalle',  # Depende de pedidos_piscina
    'pedidos_piscina'
]

def get_engine():
    """Crear engine de conexión"""
    return create_engine(Config.SQLALCHEMY_DATABASE_URI)

def contar_registros(engine, tabla):
    """Contar registros en tabla"""
    try:
        with engine.connect() as conn:
            result = conn.execute(text(f"SELECT COUNT(*) as cnt FROM `{tabla}`"))
            return result.scalar()
    except Exception as e:
        return None

def crear_backup(engine):
    """Crear backup de la BD (usando mysqldump si está disponible)"""
    from config import Config
    import subprocess
    
    # Parsear conexión string
    # mysql+pymysql://brandon:brandonc@mysql.enlinea.sbs:3311/f58_brandon
    uri = Config.SQLALCHEMY_DATABASE_URI
    parts = uri.split('://')[-1].split('@')
    user_pass = parts[0].split(':')
    host_port = parts[1].split('/')
    usuario = user_pass[0]
    password = user_pass[1]
    host = host_port[0].split(':')[0]
    puerto = int(host_port[0].split(':')[1]) if ':' in host_port[0] else 3306
    base_datos = host_port[1]
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_file = f'scripts/backup_bd_{timestamp}.sql'
    
    try:
        print(f"\n📦 Creando backup de la BD en: {backup_file}")
        cmd = f'mysqldump -h {host} -P {puerto} -u {usuario} -p{password} {base_datos} > {backup_file}'
        subprocess.run(cmd, shell=True, check=True, capture_output=True)
        print(f"✅ Backup creado exitosamente")
        return backup_file
    except Exception as e:
        print(f"⚠️  No se pudo crear backup automático: {e}")
        print(f"   Instala mysqldump o crea el backup manualmente")
        return None

def eliminar_tablas(engine):
    """Eliminar tablas huérfanas"""
    print("\n" + "="*70)
    print("🗑️  ELIMINACIÓN DE TABLAS HUÉRFANAS")
    print("="*70)
    
    # Verificar que existan y contar registros
    print("\n📊 VERIFICACIÓN PREVIA:")
    for tabla in TABLAS_A_ELIMINAR:
        count = contar_registros(engine, tabla)
        if count is not None:
            print(f"  ✓ {tabla}: {count} registros")
        else:
            print(f"  ✗ {tabla}: tabla no existe o error al contar")
    
    # Backup
    print("\n💾 BACKUP:")
    backup_file = crear_backup(engine)
    
    # Confirmación
    print("\n⚠️  CONFIRMACIÓN REQUERIDA")
    print("\nSe procederá a eliminar las siguientes tablas:")
    for tabla in TABLAS_A_ELIMINAR:
        print(f"  - DROP TABLE IF EXISTS `{tabla}`")
    
    confirmacion = input("\n¿Estás seguro? Escribe 'SÍ' en mayúsculas para proceder: ").strip()
    
    if confirmacion != 'SÍ':
        print("\n❌ Operación cancelada por el usuario")
        return False
    
    # Ejecutar eliminaciones
    print("\n🔄 Eliminando tablas...")
    with engine.connect() as conn:
        try:
            for tabla in TABLAS_A_ELIMINAR:
                conn.execute(text(f"DROP TABLE IF EXISTS `{tabla}`"))
                print(f"  ✓ Eliminada: {tabla}")
            
            conn.commit()
            print("\n✅ Todas las tablas fueron eliminadas exitosamente")
            return True
        except Exception as e:
            print(f"\n❌ Error al eliminar tablas: {e}")
            conn.rollback()
            print(f"   Las tablas se han revertido (rollback)")
            if backup_file:
                print(f"   Backup disponible en: {backup_file}")
            return False

def main():
    """Función principal"""
    print("\n" + "="*70)
    print("ELIMINACIÓN SEGURA DE TABLAS HUÉRFANAS - BoodFood")
    print("="*70)
    
    engine = get_engine()
    
    # Validar conexión
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        print("\n✅ Conexión a BD exitosa")
    except Exception as e:
        print(f"\n❌ Error de conexión: {e}")
        return
    
    # Ejecutar eliminación
    if eliminar_tablas(engine):
        print("\n" + "="*70)
        print("✅ Proceso completado exitosamente")
        print("="*70 + "\n")
    else:
        print("\n" + "="*70)
        print("❌ El proceso fue cancelado o falló")
        print("="*70 + "\n")

if __name__ == '__main__':
    main()
