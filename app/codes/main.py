from fastapi import FastAPI, HTTPException
from typing import List
from .schemas import Filme, FilmeCreate
import database



app = FastAPI(title="CRUD de Filmes JSON", version="1.0")

@app.get("/filmes", response_model=List[Filme])
def listar_filmes():
    return database.ler_filmes()

@app.post("/filmes", response_model=Filme)
def criar_filme(filme: FilmeCreate):
    return database.adicionar_filme(filme.dict())

@app.get("/filmes/{filme_id}", response_model=Filme)
def obter_filme(filme_id: int):
    filme = database.get_filme_por_id(filme_id)
    if not filme:
        raise HTTPException(status_code=404, detail="Filme não encontrado")
    return filme

@app.put("/filmes/{filme_id}", response_model=Filme)
def atualizar_filme_endpoint(filme_id: int, filme: FilmeCreate):
    filme_atualizado = database.atualizar_filme(filme_id, filme.dict())
    if not filme_atualizado:
        raise HTTPException(status_code=404, detail="Filme não encontrado")
    return filme_atualizado

@app.delete("/filmes/{filme_id}", response_model=dict)
def deletar_filme_endpoint(filme_id: int):
    sucesso = database.deletar_filme(filme_id)
    if not sucesso:
        raise HTTPException(status_code=404, detail="Filme não encontrado")
    return {"detail": "Filme deletado com sucesso"}
