from sqlalchemy import (
    Column,
    Integer,
    Numeric,
    DateTime,
)
from sqlalchemy.sql import func

from db import Base


# ==========================================================
# TABELA PRINCIPAL DE CALIBRAÇÃO
# ==========================================================

class Calibracao(Base):
    __tablename__ = "calibracao"

    id = Column(Integer, primary_key=True, index=True)

    valor_lateral = Column(
        Numeric(4, 1),
        nullable=False,
        index=True,
    )

    cubagem = Column(
        Numeric(4, 1),
        nullable=False,
        index=True,
    )

    toneladas = Column(
        Integer,
        nullable=False,
    )


# ==========================================================
# NÍVEL SUBINDO
# ==========================================================

class NSub(Base):
    __tablename__ = "n_sub"

    id = Column(Integer, primary_key=True, index=True)

    valor_central = Column(
        Numeric(4, 1),
        nullable=False,
        unique=True,
        index=True,
    )

    toneladas = Column(
        Integer,
        nullable=False,
    )


# ==========================================================
# NÍVEL DESCENDO
# ==========================================================

class NDescendo(Base):
    __tablename__ = "n_descendo"

    id = Column(Integer, primary_key=True, index=True)

    valor_lateral = Column(
        Numeric(4, 1),
        nullable=False,
        unique=True,
        index=True,
    )

    toneladas = Column(
        Integer,
        nullable=False,
    )


# ==========================================================
# HISTÓRICO DE MEDIÇÕES
# ==========================================================

class ResultadoMedicao(Base):
    __tablename__ = "resultado_medicao"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    # Silos fixos: 7, 8, 9 e 10
    silo = Column(
        Integer,
        nullable=False,
        index=True,
    )

    valor_lateral = Column(
        Numeric(4, 1),
        nullable=False,
    )

    valor_central = Column(
        Numeric(4, 1),
        nullable=False,
    )

    cubagem = Column(
        Numeric(4, 1),
        nullable=False,
    )

    toneladas = Column(
        Integer,
        nullable=False,
    )

    data_hora = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
    )