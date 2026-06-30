from pydantic import BaseModel

class XmlsItens(BaseModel):
    produto: str
    quantidade: int
    valor_unitario: float
    valor_total: float

class XmlDados(BaseModel):
    cod_Grupo: str
    data_emi: int
    id_CNPJ: str
    id_Pedido: int
    itens: list[XmlsItens]
    id_valor: float 


class XmlStorage(XmlDados):
    pass

class Storage(XmlDados):
    id: int

class Config:
    from_attributes = True
