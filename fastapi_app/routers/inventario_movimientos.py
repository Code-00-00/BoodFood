"""
Router para movimientos de inventario
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session

from fastapi_app.dependencies import get_db, get_current_user
from fastapi_app.models import Inventario, InventarioMovimiento, db

router = APIRouter()


@router.get("/inventario-movimientos", response_model=List[dict])
async def listar_movimientos(db_sess: Session = Depends(get_db)):
    movs = db_sess.query(InventarioMovimiento).order_by(InventarioMovimiento.fecha_movimiento.desc()).all()
    return [m.to_dict() for m in movs]


@router.post("/inventario-movimientos", status_code=status.HTTP_201_CREATED)
async def crear_movimiento(payload: dict, db_sess: Session = Depends(get_db), current_user = Depends(get_current_user)):
    inventario_id = payload.get('inventario_id')
    tipo = payload.get('tipo')
    cantidad = payload.get('cantidad')
    if not inventario_id or tipo not in ('entrada', 'salida') or cantidad is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='inventario_id, tipo(entrada|salida) y cantidad son requeridos')
    inv = db_sess.get(Inventario, inventario_id)
    if not inv:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Item de inventario no encontrado')

    mov = InventarioMovimiento(inventario_id=inventario_id, tipo=tipo, cantidad=cantidad, usuario_id=current_user.id, notas=payload.get('notas'))
    db_sess.add(mov)
    # Actualizar cantidad en inventario
    if tipo == 'entrada':
        inv.cantidad = float(inv.cantidad) + float(cantidad)
    else:
        inv.cantidad = float(inv.cantidad) - float(cantidad)
    db_sess.commit()
    return mov.to_dict()
