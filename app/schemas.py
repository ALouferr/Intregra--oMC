from pydantic import BaseModel

class PedidoBase(BaseModel):
    cod_Grupo: str
    data_emi: int
    id_CNPJ: str
    id_Pedido: int
    id_descricao: str 
    id_valor: float 

class PedidoCreate(PedidoBase):
    pass

class Pedido(PedidoBase):
    id: int

class Config:
    from_attributes = True
