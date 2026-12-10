
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException, Query
from sqlmodel import Session, select

from database import create_db_and_tables, get_session
from models import (
    Personagem,
    PersonagemCreate,
    PersonagemRead,
    Casa,
    CasaCreate,
    CasaRead
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(
    title="A Cidadela de Westeros",
    description="API para gerenciamento de personagens de Westeros.",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def inicio():
    return {"mensagem": "Bem-vindo à Cidadela de Westeros!"}


def validar_casa(dados: PersonagemCreate, session: Session):
    casa = session.exec(
        select(Casa).where(Casa.nome == dados.casa)
    ).first()

    if casa is None:
        raise HTTPException(
            status_code=404,
            detail="Casa não cadastrada"
        )

    if dados.casa_id is not None and dados.casa_id != casa.id:
        raise HTTPException(
            status_code=422,
            detail="O ID não corresponde à casa informada"
        )

    return casa.id


@app.post(
    "/personagens",
    response_model=PersonagemRead,
    status_code=201
)
def criar_personagem(
    personagem: PersonagemCreate,
    session: Session = Depends(get_session)
):
    casa_id = validar_casa(personagem, session)

    novo_personagem = Personagem.model_validate(personagem)
    novo_personagem.casa_id = casa_id

    session.add(novo_personagem)
    session.commit()
    session.refresh(novo_personagem)

    return novo_personagem

@app.get("/personagens", response_model=list[PersonagemRead])
def listar_personagens(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    session: Session = Depends(get_session)
):
    personagens = session.exec(
        select(Personagem)
        .order_by(Personagem.id)
        .offset(offset)
        .limit(limit)
    ).all()

    return personagens

@app.get(
    "/personagens/{id}",
    response_model=PersonagemRead
)
def consultar_personagem(
    id: int,
    session: Session = Depends(get_session)
):
    personagem = session.get(Personagem, id)

    if personagem is None:
        raise HTTPException(
            status_code=404,
            detail="Personagem não encontrado"
        )

    return personagem



@app.put(
    "/personagens/{id}",
    response_model=PersonagemRead
)
def atualizar_personagem(
    id: int,
    dados: PersonagemCreate,
    session: Session = Depends(get_session)
):
    personagem = session.get(Personagem, id)

    if personagem is None:
        raise HTTPException(
            status_code=404,
            detail="Personagem não encontrado"
        )

    casa_id = validar_casa(dados, session)

    personagem.sqlmodel_update(dados.model_dump())
    personagem.casa_id = casa_id

    session.add(personagem)
    session.commit()
    session.refresh(personagem)

    return personagem

@app.delete("/personagens/{id}")
def remover_personagem(
    id: int,
    session: Session = Depends(get_session)
):
    personagem = session.get(Personagem, id)

    if personagem is None:
        raise HTTPException(
            status_code=404,
            detail="Personagem não encontrado"
        )

    session.delete(personagem)
    session.commit()

    return {"mensagem": "Personagem removido com sucesso"}


@app.post("/casas", response_model=CasaRead, status_code=201)
def criar_casa(
    dados: CasaCreate,
    session: Session = Depends(get_session)
):
    casa_existente = session.exec(
        select(Casa).where(Casa.nome == dados.nome)
    ).first()

    if casa_existente:
        raise HTTPException(
            status_code=409,
            detail="Casa já cadastrada"
        )

    nova_casa = Casa.model_validate(dados)

    session.add(nova_casa)
    session.commit()
    session.refresh(nova_casa)

    return nova_casa


@app.get("/casas", response_model=list[CasaRead])
def listar_casas(
    session: Session = Depends(get_session)
):
    return session.exec(select(Casa)).all()


@app.get("/casas/{id}", response_model=CasaRead)
def consultar_casa(
    id: int,
    session: Session = Depends(get_session)
):
    casa = session.get(Casa, id)

    if casa is None:
        raise HTTPException(
            status_code=404,
            detail="Casa não encontrada"
        )

    return casa
