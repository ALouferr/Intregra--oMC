from fastapi import Depends
from fastapi import FastAPI
from fastapi import HTTPException

import models

from sqlalchemy.orm import Session

import database

from schemas import Pedido
from schemas import PedidoCreate

import crud


teste = database.engine
testeB = database.Base
testeG = database.get_db

app = FastAPI(
    title="Testes pedidos",
    version="0.1"
)

@app.get("/")
def home():
    return {"mensagem": "num é que funcionou"}

@app.post("/pedidos", response_model=Pedido)
def criar(
    pedido: PedidoCreate,
    db: Session =Depends(database.get_db)
):
    return crud.criar_pedido(db, pedido)


@app.get("/pedidos", response_model=list[Pedido])
def listar(db: Session = Depends(testeG)):
    return crud.listar_pedido(db)

@app.get("/pedidos/{pedidos_id}", response_model=Pedido)
def buscar(
    pedido_id: int,
    db: Session = Depends(testeG)
):
    
    pedido = crud.buscar_pedido(db, pedido_id)

    if pedido is None:
        raise HTTPException(404, "Pedido não encontrado")
    return pedido

@app.delete("/pedidos/{pedidos_id}")
def deletar(
    pedido_id: int,
    db: Session = Depends(testeG)

):
    pedido = crud.deletar_pedido(db, pedido_id)

    if pedido is None:
        raise HTTPException(404, "Pedido não Encontrado")
    

    return {"mensagem":"Pedido Excluido"}