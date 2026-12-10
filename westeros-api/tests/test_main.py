
import pytest

from fastapi.testclient import TestClient
from sqlmodel import SQLModel, Session, create_engine
from sqlalchemy.pool import StaticPool

from main import app
from database import get_session


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    SQLModel.metadata.create_all(engine)

    def get_session_override():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_session_override

    try:
        with TestClient(app) as client:
            yield client
    finally:
        app.dependency_overrides.clear()
        engine.dispose()


def test_inicio(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "mensagem": "Bem-vindo à Cidadela de Westeros!"
    }


# Função auxiliar para cadastrar uma casa
def cadastrar_casa(client):
    response = client.post("/casas", json={
        "nome": "Stark",
        "lema": "O inverno está chegando",
        "regiao": "Norte"
    })

    assert response.status_code == 201
    return response.json()


# Função auxiliar para cadastrar um personagem
def cadastrar_personagem(client):
    cadastrar_casa(client)

    response = client.post("/personagens", json={
        "nome": "Arya Stark",
        "casa": "Stark",
        "titulo": "Lady",
        "idade": 18,
        "vivo": True
    })

    assert response.status_code == 201
    return response.json()


# Testar criação de personagem
def test_criar_personagem(client):
    personagem = cadastrar_personagem(client)

    assert personagem["nome"] == "Arya Stark"
    assert personagem["casa"] == "Stark"
    assert personagem["casa_id"] is not None


# Testar listagem de personagens
def test_listar_personagens(client):
    cadastrar_personagem(client)

    response = client.get("/personagens")

    assert response.status_code == 200
    assert len(response.json()) == 1


# Testar consulta por ID
def test_consultar_personagem(client):
    personagem = cadastrar_personagem(client)

    response = client.get(
        f"/personagens/{personagem['id']}"
    )

    assert response.status_code == 200
    assert response.json()["nome"] == "Arya Stark"


# Testar atualização de personagem
def test_atualizar_personagem(client):
    personagem = cadastrar_personagem(client)

    response = client.put(
        f"/personagens/{personagem['id']}",
        json={
            "nome": "Arya Stark",
            "casa": "Stark",
            "titulo": "Exploradora",
            "idade": 19,
            "vivo": True
        }
    )

    assert response.status_code == 200
    assert response.json()["idade"] == 19
    assert response.json()["titulo"] == "Exploradora"
    assert response.json()["casa_id"] == personagem["casa_id"]


# Testar remoção de personagem
def test_remover_personagem(client):
    personagem = cadastrar_personagem(client)

    response = client.delete(
        f"/personagens/{personagem['id']}"
    )

    assert response.status_code == 200

    consulta = client.get(
        f"/personagens/{personagem['id']}"
    )

    assert consulta.status_code == 404


# Testar personagem inexistente
def test_personagem_inexistente(client):
    response = client.get("/personagens/999")

    assert response.status_code == 404


# Testar idade inválida
def test_idade_invalida(client):
    cadastrar_casa(client)

    response = client.post("/personagens", json={
        "nome": "Arya Stark",
        "casa": "Stark",
        "titulo": "Lady",
        "idade": -5,
        "vivo": True
    })

    assert response.status_code == 422


# Testar campos obrigatórios
def test_campos_obrigatorios(client):
    response = client.post("/personagens", json={
        "titulo": "Lady",
        "idade": 18,
        "vivo": True
    })

    assert response.status_code == 422


# Testar paginação
def test_paginacao(client):
    cadastrar_personagem(client)

    client.post("/personagens", json={
        "nome": "Sansa Stark",
        "casa": "Stark",
        "titulo": "Rainha do Norte",
        "idade": 21,
        "vivo": True
    })

    response = client.get(
        "/personagens?offset=0&limit=1"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["nome"] == "Arya Stark"

    response = client.get(
        "/personagens?offset=1&limit=1"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["nome"] == "Sansa Stark"


# Testar criação de casa
def test_criar_casa(client):
    casa = cadastrar_casa(client)

    assert casa["nome"] == "Stark"
    assert casa["regiao"] == "Norte"


# Testar listagem de casas
def test_listar_casas(client):
    cadastrar_casa(client)

    response = client.get("/casas")

    assert response.status_code == 200
    assert len(response.json()) == 1


# Testar consulta de casa por ID
def test_consultar_casa(client):
    casa = cadastrar_casa(client)

    response = client.get(f"/casas/{casa['id']}")

    assert response.status_code == 200
    assert response.json()["nome"] == "Stark"


# Testar casa duplicada
def test_casa_duplicada(client):
    cadastrar_casa(client)

    response = client.post("/casas", json={
        "nome": "Stark",
        "lema": "O inverno está chegando",
        "regiao": "Norte"
    })

    assert response.status_code == 409


# Testar relacionamento com casa inexistente
def test_casa_inexistente(client):
    response = client.post("/personagens", json={
        "nome": "Personagem Teste",
        "casa": "Casa Inexistente",
        "titulo": "Lord",
        "idade": 25,
        "vivo": True
    })

    assert response.status_code == 404


# Testar relacionamento com ID incorreto
def test_casa_id_invalido(client):
    cadastrar_casa(client)

    response = client.post("/personagens", json={
        "nome": "Arya Stark",
        "casa": "Stark",
        "titulo": "Lady",
        "idade": 18,
        "vivo": True,
        "casa_id": 999
    })

    assert response.status_code == 422
