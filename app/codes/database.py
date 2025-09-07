import json
from typing import List, Optional
from schemas import Filme, FilmeCreate
ARQUIVO_JSON = "filmes.json"

def carregar_filmes() -> List[Filme]:
    try:
        with open(ARQUIVO_JSON, "r", encoding="utf-8") as f:
            dados = json.load(f)
            return [Filme(**filme) for filme in dados]
    except FileNotFoundError:
        return []

def salvar_filmes(filmes: List[Filme]):
    with open(ARQUIVO_JSON, "w", encoding="utf-8") as f:
        json.dump([filme.dict() for filme in filmes], f, indent=4, ensure_ascii=False)

def listar_filmes() -> List[Filme]:
    return carregar_filmes()

def buscar_filme(filme_id: int) -> Optional[Filme]:
    filmes = carregar_filmes()
    for filme in filmes:
        if filme.id == filme_id:
            return filme
    return None

def criar_filme(filme_data: FilmeCreate) -> Filme:
    filmes = carregar_filmes()
    novo_id = max([filme.id for filme in filmes], default=0) + 1
    novo_filme = Filme(id=novo_id, **filme_data.dict())
    filmes.append(novo_filme)
    salvar_filmes(filmes)
    return novo_filme

def atualizar_filme(filme_id: int, filme_data: FilmeCreate) -> Optional[Filme]:
    filmes = carregar_filmes()
    for i, filme in enumerate(filmes):
        if filme.id == filme_id:
            filmes[i] = Filme(id=filme_id, **filme_data.dict())
            salvar_filmes(filmes)
            return filmes[i]
    return None

def deletar_filme(filme_id: int) -> bool:
    filmes = carregar_filmes()
    filmes_novos = [filme for filme in filmes if filme.id != filme_id]
    if len(filmes) == len(filmes_novos):
        return False
    salvar_filmes(filmes_novos)
    return True
