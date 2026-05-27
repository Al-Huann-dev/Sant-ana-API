from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime
)

from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.base import Base

class Registro(Base):
    __tablename__ = "registros"

    id_registro = Column(
        Integer,
        primary_key=True,
        index=True
    )

    id_produto = Column(
        Integer,
        ForeignKey("estoque.id_produto")
    )

    id_pessoa = Column(
        Integer,
        ForeignKey("pessoas.id_pessoa")
    )

    quantidade = Column(Integer, nullable=False)

    tipo_movimentacao = Column(String)

    nome_doador = Column(String)

    nome_responsavel = Column(String)

    nome_produto = Column(String)

    data = Column(
        DateTime,
        default=datetime.utcnow
    )

    pessoa = relationship(
        "Pessoa",
        back_populates="registros"
    )

    estoque = relationship(
        "Estoque",
        back_populates="registros"
    )