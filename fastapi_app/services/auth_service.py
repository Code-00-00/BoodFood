"""
Service layer para autenticación (login/register)
Soporta múltiples formatos de hash: scrypt, bcrypt, pbkdf2
"""
from sqlalchemy.orm import Session
from models import Usuario
from werkzeug.security import check_password_hash, generate_password_hash
from fastapi_app.repositories.usuarios_repo import find_by_email, create_usuario
from fastapi_app.dependencies import create_access_token
import bcrypt


def verify_password(stored_hash: str, password: str) -> bool:
    """
    Verifica contraseña contra múltiples formatos de hash.
    Soporta: scrypt, bcrypt, pbkdf2
    """
    try:
        # Si comienza con $2 es BCRYPT
        if stored_hash.startswith('$2'):
            return bcrypt.checkpw(password.encode('utf-8'), stored_hash.encode('utf-8'))
        # Si comienza con pbkdf2: o scrypt: es formato werkzeug
        elif stored_hash.startswith('pbkdf2:') or stored_hash.startswith('scrypt:'):
            return check_password_hash(stored_hash, password)
        else:
            print(f"⚠️ Formato de hash desconocido: {stored_hash[:20]}")
            return False
    except Exception as e:
        print(f"❌ Error al verificar contraseña: {str(e)}")
        return False


def login_user(db: Session, email: str, password: str):
    """Login de usuario con validación de credenciales"""
    try:
        # Limpiar espacios en blanco del email
        email = email.strip()
        
        usuario = find_by_email(db, email)
        if not usuario:
            return None, "invalid"
        
        # Usar nueva función que soporta múltiples formatos
        if not verify_password(usuario.password_hash, password):
            return None, "invalid"
        
        if not usuario.activo:
            return None, "inactive"
        
        token = create_access_token(data={"user_id": usuario.id, "email": usuario.email})
        return {
            "access_token": token,
            "token_type": "bearer",
            "user": {
                "id": usuario.id,
                "nombre": usuario.nombre,
                "apellido": usuario.apellido,
                "email": usuario.email,
                "rol": usuario.rol
            }
        }, "ok"
    except Exception as e:
        print(f"❌ Error en login_user: {str(e)}")
        import traceback
        traceback.print_exc()
        return None, f"error: {str(e)}"


def register_user(db: Session, user_data):
    existing = find_by_email(db, user_data.email)
    if existing:
        return False, "exists"
    try:
        hashed_password = generate_password_hash(user_data.password)
        nuevo_usuario = Usuario(
            nombre=user_data.nombre,
            apellido=user_data.apellido,
            email=user_data.email,
            password_hash=hashed_password,
            telefono=user_data.telefono or '',
            direccion=user_data.direccion or '',
            rol='cliente',
            activo=True,
            estado='activo',
            verificado=False
        )
        create_usuario(db, nuevo_usuario)
        return True, "created"
    except Exception as e:
        print(f"Error registrando usuario: {str(e)}")
        return False, str(e)
