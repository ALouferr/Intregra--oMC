from sqlalchemy.orm import Session
from app.models.models import Pedido, ItemPedido
from app.schemas.schemas import PedidoCreate
 
 
def criar_pedido(db: Session, pedido: PedidoCreate):
 
    # Converte cada item do schema Pydantic (pedido.itens) em uma instância
    # do model ORM ItemPedido. Sem isso, o SQLAlchemy não aceita os objetos
    # Pydantic diretamente no relationship.
    itens_orm = [
        ItemPedido(
            produto=item.produto,
            quantidade=item.quantidade,
            valor_unitario=item.valor_unitario,
            valor_total=item.valor_total,
        )
        for item in pedido.itens
    ]
 
    novo = Pedido(
        cod_Grupo=pedido.cod_Grupo,
        data_emi=pedido.data_emi,
        id_CNPJ=pedido.id_CNPJ,
        id_Pedido=pedido.id_Pedido,
        itens=itens_orm,
        id_valor=pedido.id_valor,
    )
 
    db.add(novo)
    db.commit()
    db.refresh(novo)
 
    return novo
 
 
def listar_pedido(db: Session):
    return db.query(Pedido).all()
 
 
def buscar_pedido(db: Session, pedido_id: int):
    return db.query(Pedido).filter(
        Pedido.id == pedido_id
    ).first()
 
 
def deletar_pedido(db: Session, pedido_id: int):
 
    pedido = buscar_pedido(db, pedido_id)
 
    if pedido:
        db.delete(pedido)
        db.commit()
    return pedido