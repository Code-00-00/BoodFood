"""
Router para items de pedido (añadir/quitar/listar)
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session

from fastapi_app.dependencies import get_db, get_current_user
from fastapi_app.models import Pedido, PedidoItem, MenuItem, db

router = APIRouter()


@router.get("/pedidos/{pedido_id}/items", response_model=List[dict])
async def listar_items(pedido_id: int, db_sess: Session = Depends(get_db), current_user = Depends(get_current_user)):
    pedido = db_sess.get(Pedido, pedido_id)
    if not pedido:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Pedido no encontrado')
    # permiso: el propietario o admin
    if pedido.usuario_id != current_user.id and current_user.rol != 'admin':
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Acceso denegado')
    return [it.to_dict() for it in pedido.items]


@router.post("/pedidos/{pedido_id}/items", status_code=status.HTTP_201_CREATED)
async def agregar_item(pedido_id: int, payload: dict, db_sess: Session = Depends(get_db), current_user = Depends(get_current_user)):
    pedido = db_sess.get(Pedido, pedido_id)
    if not pedido:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Pedido no encontrado')
    if pedido.estado != 'pendiente':
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Solo se pueden añadir items a pedidos pendientes')
    menu_item_id = payload.get('menu_item_id')
    cantidad = int(payload.get('cantidad', 1))
    mi = db_sess.get(MenuItem, menu_item_id)
    if not mi:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='MenuItem no encontrado')
    subtotal = float(mi.precio) * cantidad
    item = PedidoItem(pedido_id=pedido_id, menu_item_id=menu_item_id, nombre_item=mi.nombre, descripcion_item=mi.descripcion, cantidad=cantidad, precio_unitario=mi.precio, subtotal=subtotal)
    db_sess.add(item)
    # Recalcular totales simples
    pedido.items.append(item)
    pedido.calcular_total()
    db_sess.commit()
    return item.to_dict()


@router.delete("/pedidos/{pedido_id}/items/{menu_item_id}")
async def eliminar_item(pedido_id: int, menu_item_id: int, db_sess: Session = Depends(get_db), current_user = Depends(get_current_user)):
    item = db_sess.query(PedidoItem).filter_by(pedido_id=pedido_id, menu_item_id=menu_item_id).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Item no encontrado')
    db_sess.delete(item)
    # Recalcular totales
    pedido = db_sess.get(Pedido, pedido_id)
    if pedido:
        pedido.calcular_total()
    db_sess.commit()
    return {"message": "Item eliminado", "success": True}
