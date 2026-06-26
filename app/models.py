from sqlalchemy import Column, Integer, String,ARRAY, Date, Numeric, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker, validates
import re

Base = declarative_base()

class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, index=True)
    cod_Grupo = Column(String(15))
    data_emi = Column(Date)
    id_CNPJ = Column(String(18), nullable=False, unique=True)
    id_Pedido = Column(Integer)
    id_descricao = Column(String)
    id_valor = Column(Numeric)

    @validates("id_CNPJ")
    def validate_cnpj(self, key, value):
        pattern = r"^\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}$"
        if not re.match(pattern, value):
            raise ValueError("CNPJ inválido")
        return value
