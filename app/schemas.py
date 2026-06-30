from pydantic import BaseModel

class ItemPedido(BaseModel):
    produto: str
    quantidade: int
    valor_unitario: float
    valor_total: float

class PedidoBase(BaseModel):
    cod_Grupo: str
    data_emi: int
    id_CNPJ: str
    id_Pedido: int
    itens: list[ItemPedido]
    id_valor: float 


class PedidoCreate(PedidoBase):
    pass

class Pedido(PedidoBase):
    id: int

class Config:
    from_attributes = True
