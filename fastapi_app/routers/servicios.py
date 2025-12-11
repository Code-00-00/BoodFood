"""
Router para servicios (CRUD)
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session

from fastapi_app.dependencies import get_db, require_admin
from fastapi_app.models import Servicio, db

router = APIRouter()


@router.get("/servicios", response_model=List[dict])
async def listar_servicios(db_sess: Session = Depends(get_db)):
    servicios = db_sess.query(Servicio).filter_by(disponible=True).all()
    return [s.to_dict() for s in servicios]


@router.get("/servicios/{servicio_id}")
async def obtener_servicio(servicio_id: int, db_sess: Session = Depends(get_db)):
    s = db_sess.get(Servicio, servicio_id)
    if not s:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Servicio no encontrado")
    return s.to_dict()


@router.post("/servicios", status_code=status.HTTP_201_CREATED)
async def crear_servicio(payload: dict, db_sess: Session = Depends(get_db), _ = Depends(require_admin)):
    nombre = payload.get('nombre')
    tipo = payload.get('tipo')
    precio = payload.get('precio')
    if not nombre or not tipo or precio is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="nombre, tipo y precio son requeridos")
    s = Servicio(nombre=nombre, descripcion=payload.get('descripcion'), precio=precio, tipo=tipo, capacidad=payload.get('capacidad'), disponible=payload.get('disponible', True))
    db_sess.add(s)
    db_sess.commit()
    return s.to_dict()


@router.put("/servicios/{servicio_id}")
async def actualizar_servicio(servicio_id: int, payload: dict, db_sess: Session = Depends(get_db), _ = Depends(require_admin)):
    s = db_sess.get(Servicio, servicio_id)
    if not s:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Servicio no encontrado")
    for k, v in payload.items():
        if hasattr(s, k):
            setattr(s, k, v)
    db_sess.commit()
    return s.to_dict()


@router.delete("/servicios/{servicio_id}")
async def eliminar_servicio(servicio_id: int, db_sess: Session = Depends(get_db), _ = Depends(require_admin)):
    s = db_sess.get(Servicio, servicio_id)
    if not s:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Servicio no encontrado")
    db_sess.delete(s)
    db_sess.commit()
    return {"message": "Servicio eliminado", "success": True}
