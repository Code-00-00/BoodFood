"""
Router para inventario (CRUD)
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session

from fastapi_app.dependencies import get_db, require_admin
from fastapi_app.models import Inventario, InventarioMovimiento, db

router = APIRouter()


@router.get("/inventario", response_model=List[dict])
async def listar_inventario(db_sess: Session = Depends(get_db)):
    items = db_sess.query(Inventario).all()
    return [i.to_dict() for i in items]


@router.get("/inventario/{inv_id}")
async def obtener_inventario(inv_id: int, db_sess: Session = Depends(get_db)):
    item = db_sess.get(Inventario, inv_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item de inventario no encontrado")
    return item.to_dict()


@router.post("/inventario", status_code=status.HTTP_201_CREATED)
async def crear_inventario(payload: dict, db_sess: Session = Depends(get_db), _ = Depends(require_admin)):
    nombre = payload.get('nombre')
    unidad = payload.get('unidad')
    cantidad = payload.get('cantidad', 0)
    if not nombre or not unidad:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="nombre y unidad son requeridos")
    it = Inventario(nombre=nombre, descripcion=payload.get('descripcion'), cantidad=cantidad, unidad=unidad, precio_unitario=payload.get('precio_unitario'), stock_minimo=payload.get('stock_minimo', 0))
    db_sess.add(it)
    db_sess.commit()
    return it.to_dict()


@router.put("/inventario/{inv_id}")
async def actualizar_inventario(inv_id: int, payload: dict, db_sess: Session = Depends(get_db), _ = Depends(require_admin)):
    item = db_sess.get(Inventario, inv_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item de inventario no encontrado")
    for k, v in payload.items():
        if hasattr(item, k):
            setattr(item, k, v)
    db_sess.commit()
    return item.to_dict()


@router.delete("/inventario/{inv_id}")
async def eliminar_inventario(inv_id: int, db_sess: Session = Depends(get_db), _ = Depends(require_admin)):
    item = db_sess.get(Inventario, inv_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item de inventario no encontrado")
    db_sess.delete(item)
    db_sess.commit()
    return {"message": "Item eliminado", "success": True}
