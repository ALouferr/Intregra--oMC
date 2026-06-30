import List

from sqlalchemy import Column, Integer, String,ARRAY, Date, Numeric, create_engine, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, validates, relationship, Mapped , mapped_column
import re

Base2 = declarative_base()
#possivel alteração futura para comportar corretamente

class Imposto(Base2):
    __tablename__ = "impostos"

    id = Column(Integer, primary_key=True, index=True)
    Name_tribute = Column(String)
    valueTribute = Column(Numeric)

class XmlsItem(Base2):
    __tablename__ = "xmlItem"

    id = Column(Integer, primary_key=True, index=True)
    nameItem = Column(String)
    ncm = Column(Integer)
    value = Column(Numeric)


class XmlsDados(Base2):
    __tablename__ = "xmlData"
 
    id = Column(Integer, primary_key=True, index=True)
    data_emissão = Column(Date)
    cnpj_info = Column(String(18), nullable=False, unique=True)
    cnpj_fornecedor = Column(String(18), nullable=False, unique=True)
    natureza_operacao = Column(String)
    valor_total = Column(Numeric)
    data_vencimento = Column(Date)
    impostos = Column(String)

    


