
# A Cidadela de Westeros

API REST desenvolvida em Python para o gerenciamento de personagens e casas nobres do universo de Game of Thrones.

## 1. Sobre o projeto

Este projeto foi desenvolvido como atividade prática da trilha de Inteligência Artificial e Dados do programa Geração Caldeira 2026.

A proposta consiste na construção de uma API REST que permita cadastrar, consultar, atualizar e remover personagens de Westeros, aplicando conceitos de desenvolvimento backend, persistência de dados, validação de informações e testes automatizados.

O projeto foi desenvolvido contemplando os três níveis de complexidade propostos na atividade.

## 2. Objetivos

- Desenvolver uma API REST utilizando Python e FastAPI.
- Implementar as operações de CRUD.
- Aplicar validações de dados utilizando Pydantic.
- Implementar persistência de dados com SQLite.
- Utilizar SQLModel para modelagem e manipulação do banco de dados.
- Implementar paginação de resultados.
- Estabelecer relacionamentos entre entidades.
- Desenvolver testes automatizados utilizando Pytest.
- Documentar e validar os endpoints através do Swagger UI.

## 3. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem de programação |
| FastAPI | Desenvolvimento da API REST |
| Pydantic | Validação de dados |
| SQLModel | Modelagem e manipulação do banco de dados |
| SQLite | Banco de dados relacional |
| Uvicorn | Servidor ASGI |
| Pytest | Testes automatizados |
| HTTPX | Requisições HTTP nos testes |
| Swagger UI | Documentação interativa da API |
| Git | Controle de versão |
| GitHub | Armazenamento e versionamento do projeto |
| GitHub Codespaces | Ambiente de desenvolvimento |

## 4. Estrutura do projeto

```text
westeros-api/
├── screenshots/
├── tests/
│   └── test_main.py
├── main.py
├── models.py
├── database.py
├── requirements.txt
└── README.md
```

### Descrição dos arquivos

- `main.py`: configuração da aplicação, endpoints e regras de negócio.
- `models.py`: definição dos modelos de dados e validações.
- `database.py`: configuração da conexão com o banco de dados SQLite.
- `requirements.txt`: dependências necessárias para execução do projeto.
- `tests/test_main.py`: testes automatizados da API.
- `screenshots/`: evidências dos testes realizados.
- `README.md`: documentação do projeto.

## 5. Funcionalidades implementadas

### Nível 1 — CRUD de personagens

- Cadastro de personagens.
- Listagem de personagens.
- Consulta de personagem por ID.
- Atualização de personagens.
- Remoção de personagens.
- Tratamento de registros inexistentes.

### Nível 2 — Persistência e validação

- Persistência de dados utilizando SQLite.
- Modelagem de dados utilizando SQLModel.
- Validação de campos obrigatórios.
- Validação de idade não negativa.
- Tratamento de erros HTTP.
- Documentação interativa através do Swagger UI.

### Nível 3 — Funcionalidades adicionais

- Cadastro de casas nobres.
- Listagem e consulta de casas.
- Relacionamento entre personagens e casas.
- Validação da integridade do relacionamento.
- Prevenção de cadastro duplicado de casas pela API.
- Paginação de personagens.
- Testes automatizados utilizando Pytest.

## 6. Modelagem de dados

### Entidade Personagem

| Campo | Tipo | Descrição |
|---|---|---|
| id | Integer | Identificador único |
| nome | String | Nome do personagem |
| casa | String | Nome da casa |
| titulo | String | Título do personagem |
| idade | Integer | Idade do personagem |
| vivo | Boolean | Estado de vida |
| casa_id | Integer | Chave estrangeira da casa |

### Entidade Casa

| Campo | Tipo | Descrição |
|---|---|---|
| id | Integer | Identificador único |
| nome | String | Nome da casa |
| lema | String | Lema da casa |
| regiao | String | Região de origem |

### Relacionamento entre entidades

O relacionamento entre Casa e Personagem é do tipo um para muitos (1:N).

Uma casa pode possuir diversos personagens associados, enquanto cada personagem cadastrado pela API pertence a uma casa.

```text
CASA
  |
  | 1
  |
  | N
  |
PERSONAGEM
```

O campo `casa_id` representa a chave estrangeira responsável pelo vínculo entre as entidades.

## 7. Endpoints da API

### Geral

| Método | Endpoint | Descrição |
|---|---|---|
| GET | / | Mensagem inicial da API |

### Personagens

| Método | Endpoint | Descrição |
|---|---|---|
| POST | /personagens | Cadastrar personagem |
| GET | /personagens | Listar personagens |
| GET | /personagens/{id} | Consultar personagem |
| PUT | /personagens/{id} | Atualizar personagem |
| DELETE | /personagens/{id} | Remover personagem |

### Casas

| Método | Endpoint | Descrição |
|---|---|---|
| POST | /casas | Cadastrar casa |
| GET | /casas | Listar casas |
| GET | /casas/{id} | Consultar casa |

## 8. Regras de negócio

- O nome do personagem é obrigatório.
- O nome da casa é obrigatório.
- A idade deve ser maior ou igual a zero.
- A casa deve estar previamente cadastrada.
- O identificador da casa, quando informado, deve corresponder ao nome da casa.
- Não é permitido cadastrar casas com nomes duplicados pela API.
- Personagens inexistentes retornam erro HTTP 404.
- Dados inválidos retornam erro HTTP 422.
- O parâmetro offset deve ser maior ou igual a zero.
- O parâmetro limit deve estar entre 1 e 100.

## 9. Instalação e execução

### Pré-requisitos

- Python 3.10 ou superior.
- Git.
- Terminal de comandos.

### Clonar o repositório

```bash
git clone https://github.com/coded-by-ray/GC_IA_Dados_2026.git
```

### Acessar a pasta do projeto

```bash
cd GC_IA_Dados_2026/westeros-api
```

### Criar o ambiente virtual

```bash
python -m venv .venv
```

### Ativar o ambiente virtual

Linux ou GitHub Codespaces:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Instalar as dependências

```bash
pip install -r requirements.txt
```

### Executar a aplicação

```bash
uvicorn main:app --reload
```

A aplicação estará disponível em:

```text
http://localhost:8000
```

### Executar no GitHub Codespaces

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Acesse a porta 8000 disponibilizada pelo Codespaces.

O banco de dados SQLite será criado automaticamente durante a inicialização da aplicação.

## 10. Documentação interativa

A documentação da API pode ser acessada através do Swagger UI:

```text
http://localhost:8000/docs
```

Também está disponível a documentação alternativa ReDoc:

```text
http://localhost:8000/redoc
```

No GitHub Codespaces, utilize o endereço da porta encaminhada seguido de `/docs` ou `/redoc`.

## 11. Exemplos de utilização

### Cadastro de casa

Endpoint:

```text
POST /casas
```

Corpo da requisição:

```json
{
  "nome": "Stark",
  "lema": "O inverno está chegando",
  "regiao": "Norte"
}
```

### Cadastro de personagem

Após cadastrar a casa correspondente, utilize:

```text
POST /personagens
```

Corpo da requisição:

```json
{
  "nome": "Arya Stark",
  "casa": "Stark",
  "titulo": "Exploradora de Westeros",
  "idade": 19,
  "vivo": true
}
```

O identificador da casa será associado automaticamente ao personagem.

### Paginação

```text
GET /personagens?offset=0&limit=10
```

- `offset`: quantidade de registros ignorados.
- `limit`: quantidade máxima de registros retornados.

## 12. Códigos de resposta HTTP

| Código | Descrição |
|---|---|
| 200 | Requisição realizada com sucesso |
| 201 | Registro criado com sucesso |
| 404 | Registro não encontrado |
| 409 | Conflito por duplicidade |
| 422 | Erro de validação dos dados |

## 13. Evidências de funcionamento

As evidências a seguir foram obtidas durante as diferentes etapas de desenvolvimento e validação da API através do Swagger UI.

### 13.1. Cadastro de personagem

Retorno HTTP 201, confirmando a criação do personagem.

![Cadastro de personagem](screenshots/01_post_criar_personagem.png)

### 13.2. Listagem de personagens

Retorno HTTP 200, apresentando os personagens cadastrados.

![Listagem de personagens](screenshots/02_get_listar_personagens.png)

### 13.3. Consulta por ID

Consulta individual de um personagem.

![Consulta de personagem](screenshots/03_get_consultar_personagem.png)

### 13.4. Personagem inexistente

Tratamento de registros inexistentes com retorno HTTP 404.

![Personagem inexistente](screenshots/04_erro_404_personagem.png)

### 13.5. Atualização de personagem

Alteração das informações de um personagem cadastrado.

![Atualização de personagem](screenshots/05_put_atualizar_personagem.png)

### 13.6. Remoção de personagem

Confirmação da exclusão de um registro.

![Remoção de personagem](screenshots/06_delete_remover_personagem.png)

### 13.7. Validação de idade negativa

Retorno HTTP 422 ao informar uma idade inválida.

![Validação de idade](screenshots/07_validacao_idade_negativa.png)

### 13.8. Validação de nome obrigatório

Retorno HTTP 422 pela ausência do campo nome.

![Validação de nome](screenshots/08_validacao_nome_obrigatorio.png)

### 13.9. Validação de casa obrigatória

Retorno HTTP 422 pela ausência do campo casa.

![Validação de casa](screenshots/09_validacao_casa_obrigatoria.png)

### 13.10. Listagem após atualização

Consulta dos dados atualizados do personagem.

![Listagem atualizada](screenshots/10_listagem_apos_atualizacao.png)

### 13.11. Consulta posterior dos registros

Nova consulta demonstrando a disponibilidade dos dados cadastrados.

![Consulta posterior](screenshots/11_listagem_posterior.png)

### 13.12. Retorno de lista vazia

Resposta da API quando a consulta não retorna registros.

![Lista vazia](screenshots/12_retorno_lista_vazia.png)

### 13.13. Validação do parâmetro offset

Validação apresentada pelo Swagger UI ao informar um offset negativo.

![Offset inválido](screenshots/13_paginacao_offset_invalido.png)

### 13.14. Validação do parâmetro limit

Validação apresentada pelo Swagger UI ao ultrapassar o limite permitido de 100 registros.

![Limit inválido](screenshots/14_paginacao_limit_invalido.png)

### 13.15. Listagem de casas

Consulta das casas cadastradas no banco de dados.

![Listagem de casas](screenshots/15_get_listar_casas.png)

### 13.16. Relacionamento entre personagem e casa

Cadastro de personagem com associação à casa correspondente.

![Relacionamento entre entidades](screenshots/16_post_personagem_com_casa.png)

### 13.17. Casa inexistente

Retorno HTTP 404 ao tentar cadastrar um personagem em uma casa não cadastrada.

![Casa inexistente](screenshots/17_erro_404_casa_inexistente.png)

### 13.18. Identificador de casa inválido

Retorno HTTP 422 quando o identificador não corresponde à casa informada.

![Identificador inválido](screenshots/18_erro_422_casa_id_invalido.png)

### 13.19. Atualização mantendo relacionamento

Atualização de personagem preservando o vínculo com sua casa.

![Atualização do relacionamento](screenshots/19_put_personagem_com_casa.png)

## 14. Testes automatizados

Os testes foram desenvolvidos utilizando Pytest e TestClient, com um banco de dados temporário em memória para as requisições de teste.

### Executar os testes

```bash
python -m pytest -v
```

### Cenários testados

1. Página inicial.
2. Criação de personagem.
3. Listagem de personagens.
4. Consulta de personagem por ID.
5. Atualização de personagem.
6. Remoção de personagem.
7. Consulta de personagem inexistente.
8. Validação de idade inválida.
9. Validação de campos obrigatórios.
10. Paginação de personagens.
11. Criação de casa.
12. Listagem de casas.
13. Consulta de casa por ID.
14. Validação de casa duplicada.
15. Validação de casa inexistente.
16. Validação de identificador de casa incompatível.

### Resultado obtido

| Indicador | Resultado |
|---|---|
| Total de testes | 16 |
| Testes aprovados | 16 |
| Testes reprovados | 0 |
| Avisos | 1 |
| Taxa de aprovação | 100% |
| Tempo de execução registrado | 1,22 segundos |

O aviso apresentado está relacionado à descontinuação de uma dependência utilizada pelo TestClient e não impediu a aprovação dos testes.

![Resultado dos testes automatizados](screenshots/20_pytest_16_testes_aprovados.png)

## 15. Aprendizados desenvolvidos

Durante o desenvolvimento deste projeto, foram aplicados conhecimentos relacionados a:

- Desenvolvimento de APIs REST.
- Operações de CRUD.
- Programação em Python.
- Modelagem de bancos de dados relacionais.
- Persistência de informações.
- Validação de dados e regras de negócio.
- Tratamento de exceções.
- Relacionamento entre entidades.
- Paginação de resultados.
- Testes automatizados.
- Documentação técnica.
- Controle de versão com Git e GitHub.

## 16. Considerações finais

O projeto A Cidadela de Westeros possibilitou a aplicação prática dos conceitos de desenvolvimento backend e gerenciamento de dados, integrando diferentes tecnologias para a construção de uma API REST.

A implementação contemplou as funcionalidades básicas de CRUD, persistência de dados, validações, relacionamento entre entidades, paginação e testes automatizados.

Os resultados obtidos demonstram o funcionamento dos cenários avaliados, com a aprovação dos 16 testes automatizados implementados.

## 17. Autoria

**Rayssa Soares da Silva**

Aluna do Geração Caldeira 2026 — Trilha de IA e Dados.

GitHub: [coded-by-ray](https://github.com/coded-by-ray)

Projeto desenvolvido para fins educacionais.
