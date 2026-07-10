from sqlalchemy import Column
from sqlalchemy import Float
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String

from backend.db import Base


class Silo(Base):
    __tablename__ = "silos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(50), nullable=False)


class Calibracao(Base):
    __tablename__ = "calibracao"

    id = Column(Integer, primary_key=True, index=True)

    silo_id = Column(
        Integer,
        ForeignKey("silos.id"),
        nullable=False
    )

    # Eixo Y da tabela
    valor_lateral = Column(
        Float,
        nullable=False,
        index=True
    )

    # Eixo X da tabela (VL - VC)
    cubagem = Column(
        Float,
        nullable=False,
        index=True
    )

    # Resultado da tabela
    toneladas = Column(
        Float,
        nullable=False
    )


class NDescendo(Base):
    __tablename__ = "n_descendo"

    id = Column(Integer, primary_key=True, index=True)

    valor_lateral = Column(
        Float,
        nullable=False,
        index=True
    )

    toneladas = Column(
        Float,
        nullable=False
    )


class NSub(Base):
    __tablename__ = "n_sub"

    id = Column(Integer, primary_key=True, index=True)

    valor_central = Column(
        Float,
        nullable=False,
        index=True
    )

    toneladas = Column(
        Float,
        nullable=False
    )