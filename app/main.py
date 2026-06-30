from fastapi import Depends
from fastapi import FastAPI
from fastapi import HTTPException
from fastapi.middleware.cors import CORSMiddleware 
from sqlalchemy.orm import Session
from app import database
testeG = database.get_db
import app.models.models
from app.schemas.schemas import Pedido, PedidoCreate
import app.services.crud as crud



database.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Testes pedidos", version="0.1")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"mensagem": "Ativo"}

@app.post("/pedidos", response_model=Pedido)
def criar(pedido: PedidoCreate, db: Session = Depends(database.get_db)):
    return crud.criar_pedido(db, pedido)

@app.get("/pedidos", response_model=list[Pedido])
def listar(db: Session = Depends(testeG)):
    return crud.listar_pedido(db)

@app.get("/pedidos/{pedido_id}", response_model=Pedido)
def buscar(pedido_id: int, db: Session = Depends(testeG)):
    pedido = crud.buscar_pedido(db, pedido_id)
    if pedido is None:
        raise HTTPException(404, "Pedido não encontrado")
    return pedido

@app.delete("/pedidos/{pedido_id}")
def deletar(pedido_id: int, db: Session = Depends(testeG)):
    pedido = crud.deletar_pedido(db, pedido_id)
    if pedido is None:
        raise HTTPException(404, "Pedido não Encontrado")
    return {"mensagem": "Pedido Excluido"}