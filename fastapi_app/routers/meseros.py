"""
Router para meseros (CRUD)
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session

from fastapi_app.dependencies import get_db, require_admin
from fastapi_app.models import Mesero, db

router = APIRouter()


@router.get("/meseros", response_model=List[dict])
async def listar_meseros(db_sess: Session = Depends(get_db)):
    ms = db_sess.query(Mesero).all()
    return [m.to_dict() for m in ms]


@router.get("/meseros/{mesero_id}")
async def obtener_mesero(mesero_id: int, db_sess: Session = Depends(get_db)):
    m = db_sess.get(Mesero, mesero_id)
    if not m:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mesero no encontrado')
    return m.to_dict()


@router.post("/meseros", status_code=status.HTTP_201_CREATED)
async def crear_mesero(payload: dict, db_sess: Session = Depends(get_db), _ = Depends(require_admin)):
    nombre = payload.get('nombre')
    if not nombre:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='nombre es requerido')
    m = Mesero(nombre=nombre, foto=payload.get('foto'), especialidad=payload.get('especialidad'), disponible=payload.get('disponible', True))
    db_sess.add(m)
    db_sess.commit()
    return m.to_dict()


@router.put("/meseros/{mesero_id}")
async def actualizar_mesero(mesero_id: int, payload: dict, db_sess: Session = Depends(get_db), _ = Depends(require_admin)):
    m = db_sess.get(Mesero, mesero_id)
    if not m:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mesero no encontrado')
    for k, v in payload.items():
        if hasattr(m, k):
            setattr(m, k, v)
    db_sess.commit()
    return m.to_dict()


@router.delete("/meseros/{mesero_id}")
async def eliminar_mesero(mesero_id: int, db_sess: Session = Depends(get_db), _ = Depends(require_admin)):
    m = db_sess.get(Mesero, mesero_id)
    if not m:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Mesero no encontrado')
    db_sess.delete(m)
    db_sess.commit()
    return {"message": "Mesero eliminado", "success": True}
