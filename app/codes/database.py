import json
from pathlib import Path
from typing import List
from .models import Filme

DB_FILE = Path("filmes.json")

# Ler filmes do JSON
def ler_filmes() -> List[Filme]:
    if not DB_FILE.exists():
        return []
    with DB_FILE.open("r", encoding="utf-8") as f:
        filmes_data = json.load(f)
        return [Filme(**filme) for filme in filmes_data]

# Salvar filmes no JSON
def salvar_filmes(filmes: List[Filme]):
    with DB_FILE.open("w", encoding="utf-8") as f:
        json.dump([filme.__dict__ for filme in filmes], f, indent=4)

# Obter filme por ID
def get_filme_por_id(filme_id: int) -> Filme | None:
    filmes = ler_filmes()
    for filme in filmes:
        if filme.id == filme_id:
            return filme
    return None

# Adicionar novo filme
def adicionar_filme(filme_data: dict) -> Filme:
    filmes = ler_filmes()
    novo_id = max([f.id for f in filmes], default=0) + 1
    filme = Filme(id=novo_id, **filme_data)
    filmes.append(filme)
    salvar_filmes(filmes)
    return filme
