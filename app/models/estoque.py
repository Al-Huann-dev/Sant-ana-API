from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database.base import Base

class Estoque(Base):
    __tablename__ = "estoque"

    id_produto = Column(Integer, primary_key=True, index=True)

    nome_produto = Column(String, nullable=False)

    quantidade_atual = Column(Integer, nullable=False)

    quantidade_minima = Column(Integer, nullable=False)

    registros = relationship(
        "Registro",
        back_populates="estoque"
    )