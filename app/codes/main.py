from fastapi import FastAPI, HTTPException
from typing import List
import database
from schemas import Filme, FilmeCreate

app = FastAPI(title="CRUD de Filmes")

@app.get("/filmes", response_model=List[Filme])
def listar_todos_filmes():
    return database.listar_filmes()

@app.get("/filmes/{filme_id}", response_model=Filme)
def obter_filme(filme_id: int):
    filme = database.buscar_filme(filme_id)
    if not filme:
        raise HTTPException(status_code=404, detail="Filme não encontrado")
    return filme

@app.post("/filmes", response_model=Filme)
def criar_novo_filme(filme: FilmeCreate):
    return database.criar_filme(filme)

@app.put("/filmes/{filme_id}", response_model=Filme)
def atualizar_filme(filme_id: int, filme: FilmeCreate):
    filme_atualizado = database.atualizar_filme(filme_id, filme)
    if not filme_atualizado:
        raise HTTPException(status_code=404, detail="Filme não encontrado")
    return filme_atualizado

@app.delete("/filmes/{filme_id}")
def deletar_filme(filme_id: int):
    sucesso = database.deletar_filme(filme_id)
    if not sucesso:
        raise HTTPException(status_code=404, detail="Filme não encontrado")
    return {"detail": "Filme deletado com sucesso"}
