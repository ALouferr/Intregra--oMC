from sqlalchemy.orm import Session
from models import Pedido
from schemas import PedidoCreate

def criar_pedido(db: Session, pedido: PedidoCreate):

    novo = Pedido (

    cod_Grupo = pedido.cod_Grupo,
    data_emi = pedido.data_emi,
    id_CNPJ = pedido.id_CNPJ,
    id_Pedido = pedido.id_Pedido,
    id_descricao = pedido.id_descricao,
    id_valor = pedido.id_valor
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