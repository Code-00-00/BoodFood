"""
Router para categorías (CRUD simple)
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session

from fastapi_app.dependencies import get_db, require_admin
from fastapi_app.models import Categoria, MenuItem, db

router = APIRouter()


@router.get("/categorias", response_model=List[dict])
async def listar_categorias(db_sess: Session = Depends(get_db)):
    cats = db_sess.query(Categoria).order_by(Categoria.orden).all()
    return [c.to_dict() for c in cats]


@router.get("/categorias/{categoria_id}")
async def obtener_categoria(categoria_id: int, db_sess: Session = Depends(get_db)):
    cat = db_sess.get(Categoria, categoria_id)
    if not cat:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada")
    return cat.to_dict()


@router.post("/categorias", status_code=status.HTTP_201_CREATED)
async def crear_categoria(payload: dict, db_sess: Session = Depends(get_db), _ = Depends(require_admin)):
    nombre = payload.get('nombre')
    if not nombre:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="nombre es requerido")
    cat = Categoria(nombre=nombre, descripcion=payload.get('descripcion'), orden=payload.get('orden', 0))
    db_sess.add(cat)
    db_sess.commit()
    return cat.to_dict()


@router.put("/categorias/{categoria_id}")
async def actualizar_categoria(categoria_id: int, payload: dict, db_sess: Session = Depends(get_db), _ = Depends(require_admin)):
    cat = db_sess.get(Categoria, categoria_id)
    if not cat:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada")
    for k, v in payload.items():
        if hasattr(cat, k):
            setattr(cat, k, v)
    db_sess.commit()
    return cat.to_dict()


@router.delete("/categorias/{categoria_id}")
async def eliminar_categoria(categoria_id: int, db_sess: Session = Depends(get_db), _ = Depends(require_admin)):
    cat = db_sess.get(Categoria, categoria_id)
    if not cat:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada")
    # Opcional: evitar eliminación si tiene items
    items = db_sess.query(MenuItem).filter_by(categoria_id=categoria_id).count()
    if items > 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="La categoría tiene items asociados")
    db_sess.delete(cat)
    db_sess.commit()
    return {"message": "Categoría eliminada", "success": True}
