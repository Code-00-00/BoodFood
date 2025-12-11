"""
Routers de autenticación (login/register) usando auth_service
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi_app.dependencies import get_db
from fastapi_app.schemas import LoginRequest, LoginResponse, RegisterRequest, MessageResponse
from fastapi_app.services.auth_service import login_user, register_user

router = APIRouter()


@router.post("/auth/login", response_model=LoginResponse)
async def login(credentials: LoginRequest, db: Session = Depends(get_db)):
	try:
		res, status_code = login_user(db, credentials.email, credentials.password)
		if status_code != 'ok':
			if status_code == 'inactive':
				raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Usuario inactivo")
			if status_code.startswith('error:'):
				error_msg = status_code.replace('error:', '').strip()
				print(f"❌ Error de base de datos en login: {error_msg}")
				raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Error al conectar con la base de datos")
			raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales inválidas")
		return res
	except HTTPException:
		raise
	except Exception as e:
		print(f"❌ Error no capturado en login: {str(e)}")
		import traceback
		traceback.print_exc()
		raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Error interno: {str(e)}")


@router.post("/auth/register", response_model=MessageResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: RegisterRequest, db: Session = Depends(get_db)):
	try:
		ok, reason = register_user(db, user_data)
		if not ok:
			if reason == 'exists':
				raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="El email ya está registrado")
			raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Error al registrar usuario: {reason}")
		return {"message": "Usuario registrado exitosamente", "success": True}
	except HTTPException:
		raise
	except Exception as e:
		print(f"❌ Error en registro: {str(e)}")
		raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Error interno del servidor: {str(e)}")
