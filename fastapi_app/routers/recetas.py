"""
Router para recetas (relación MenuItem <-> Inventario)
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session

from fastapi_app.dependencies import get_db, require_admin
from fastapi_app.models import Receta, MenuItem, Inventario, db

router = APIRouter()


@router.get("/recetas", response_model=List[dict])
async def listar_recetas(db_sess: Session = Depends(get_db)):
    r = db_sess.query(Receta).all()
    return [x.to_dict() for x in r]


@router.get("/recetas/{receta_id}")
async def obtener_receta(receta_id: int, db_sess: Session = Depends(get_db)):
    r = db_sess.get(Receta, receta_id)
    if not r:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Receta no encontrada')
    return r.to_dict()


@router.post("/recetas", status_code=status.HTTP_201_CREATED)
async def crear_receta(payload: dict, db_sess: Session = Depends(get_db), _ = Depends(require_admin)):
    menu_item_id = payload.get('menu_item_id')
    inventario_id = payload.get('inventario_id')
    cantidad = payload.get('cantidad_usada') or payload.get('cantidad')
    if not menu_item_id or not inventario_id or cantidad is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='menu_item_id, inventario_id y cantidad_usada son requeridos')
    # Validar existencia
    if not db_sess.get(MenuItem, menu_item_id) or not db_sess.get(Inventario, inventario_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='MenuItem o Inventario no encontrado')
    rec = Receta(menu_item_id=menu_item_id, inventario_id=inventario_id, cantidad_usada=cantidad)
    db_sess.add(rec)
    db_sess.commit()
    return rec.to_dict()


@router.delete("/recetas/{receta_id}")
async def eliminar_receta(receta_id: int, db_sess: Session = Depends(get_db), _ = Depends(require_admin)):
    r = db_sess.get(Receta, receta_id)
    if not r:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Receta no encontrada')
    db_sess.delete(r)
    db_sess.commit()
    return {"message": "Receta eliminada", "success": True}
