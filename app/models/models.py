from typing import List
from app.database import Base


from sqlalchemy import Column, Integer, String, Date, Numeric, ForeignKey
from sqlalchemy.orm import  validates, relationship
import re


#possivel alteração futura para comportar corretamente


class ItemPedido(Base):
    __tablename__ = "item_pedido"
 
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    produto = Column(String(100))
    quantidade = Column(Integer)
    valor_unitario = Column(Numeric)
    valor_total = Column(Numeric)
 
    # FK que faltava — sem isso o SQLAlchemy não sabe como ligar
    # item_pedido a pedidos, e o mapper falha ao inicializar.
    pedido_id = Column(Integer, ForeignKey("pedidos.id"))
 
    # Lado "de volta" do relacionamento (espelha Pedido.itens)
    pedido = relationship("Pedido", back_populates="itens")

class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, index=True)
    cod_Grupo = Column(String(15))
    data_emi = Column(Integer)
    id_CNPJ = Column(String(18), nullable=False, unique=True)
    id_Pedido = Column(Integer)
   
    itens = relationship("ItemPedido", back_populates="pedido", cascade="all, delete-orphan")

    id_valor = Column(Numeric)

    @validates("id_CNPJ")
    def validate_cnpj(self, key, value):
        pattern = r"^\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}$"
        if not re.match(pattern, value):
            raise ValueError("CNPJ inválido")
        return value
