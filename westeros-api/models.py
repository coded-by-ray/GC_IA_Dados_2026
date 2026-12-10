
from sqlmodel import SQLModel, Field


class PersonagemBase(SQLModel):
    nome: str = Field(min_length=1)
    casa: str = Field(min_length=1)
    titulo: str
    idade: int = Field(ge=0)
    vivo: bool = True
    casa_id: int | None = Field(
        default=None,
        foreign_key="casa.id"
    )


class Personagem(PersonagemBase, table=True):
    id: int | None = Field(default=None, primary_key=True)


class PersonagemCreate(PersonagemBase):
    pass


class PersonagemRead(PersonagemBase):
    id: int


class CasaBase(SQLModel):
    nome: str = Field(min_length=1)
    lema: str
    regiao: str


class Casa(CasaBase, table=True):
    id: int | None = Field(
        default=None,
        primary_key=True
    )


class CasaCreate(CasaBase):
    pass


class CasaRead(CasaBase):
    id: int
