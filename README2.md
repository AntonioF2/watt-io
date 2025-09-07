CRUD de Filmes com FastAPI e JSON

Este projeto implementa um CRUD de filmes utilizando Python, FastAPI e persistência em arquivo JSON.
Não utiliza bancos de dados externos nem Docker. Você pode criar, listar, atualizar e deletar filmes via API REST.

==================================================
Estrutura do projeto

app/
└── codes/
    ├── main.py        # Entrypoint FastAPI
    ├── database.py    # Funções CRUD + persistência JSON
    ├── schemas.py     # Modelos Pydantic
    └── filmes.json    # Arquivo JSON para persistência

> O arquivo filmes.json deve existir e estar inicializado com []

==================================================
Tecnologias necessárias

- Python 3.10 ou superior
- FastAPI
- Uvicorn
- Pydantic

==================================================
Instalação das dependências

1. Instale as dependências:

   cd app/codes

   pip install -r requirements.txt   

==================================================
Executando a aplicação

1. Navegue até o diretório instalado (no meu caso "CODES"):

   cd app/codes

2. Rode o servidor com Uvicorn:

   uvicorn main:app --reload

- O parâmetro --reload reinicia automaticamente o servidor ao alterar o código.
- Acesse a documentação interativa no navegador:

   http://127.0.0.1:8000/docs

==================================================
Endpoints disponíveis

GET    /filmes            - Lista todos os filmes
GET    /filmes/{id}       - Retorna um filme pelo ID
POST   /filmes            - Cria um novo filme
PUT    /filmes/{id}       - Atualiza um filme pelo ID
DELETE /filmes/{id}       - Deleta um filme pelo ID

==================================================
Exemplos de requisições com curl

Criar um filme:

curl -X POST http://127.0.0.1:8000/filmes -H "Content-Type: application/json" -d "{\"titulo\": \"Matrix\", \"diretor\": \"Wachowski\", \"ano\": 1999}"

Listar filmes:

curl -X GET http://127.0.0.1:8000/filmes

Buscar filme por ID:

curl -X GET http://127.0.0.1:8000/filmes/1

Atualizar filme:

curl -X PUT http://127.0.0.1:8000/filmes/1 -H "Content-Type: application/json" -d "{\"titulo\": \"Matrix Reloaded\", \"diretor\": \"Wachowski\", \"ano\": 2003}"

Deletar filme:

curl -X DELETE http://127.0.0.1:8000/filmes/1

==================================================
Observações

- Todos os filmes são persistidos em filmes.json.
- A documentação interativa /docs permite testar todos os endpoints sem usar o terminal.