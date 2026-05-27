from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database.base import Base

class Pessoa(Base):
    __tablename__ = "pessoas"

    id_pessoa = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    designacao = Column(String)

    registros = relationship(
        "Registro",
        back_populates="pessoa"
    )