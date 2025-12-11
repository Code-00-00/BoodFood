"""
Endpoints para piscina (productos + servicios)
"""
from fastapi import APIRouter, Depends
from typing import List
from sqlalchemy.orm import Session

from fastapi_app.dependencies import get_db
from fastapi_app.models import MenuItem, Servicio

router = APIRouter()


@router.get("/piscina/productos", response_model=List[dict])
async def productos_piscina(db_sess: Session = Depends(get_db)):
    # Heurística: productos del menú que contengan 'piscina' en su nombre o categoría
    items = db_sess.query(MenuItem).filter(MenuItem.disponible == True).all()
    filtered = [it.to_dict() for it in items if ('piscina' in (it.nombre or '').lower()) or (it.categoria_nombre and 'piscina' in it.categoria_nombre.lower())]
    return filtered


@router.get("/piscina/servicios", response_model=List[dict])
async def servicios_piscina(db_sess: Session = Depends(get_db)):
    servicios = db_sess.query(Servicio).filter_by(tipo='piscina', disponible=True).all()
    return [s.to_dict() for s in servicios]
