from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from config import (
    DATABASE_URL,
    SQLALCHEMY_ECHO,
    SQLALCHEMY_POOL_PRE_PING,
    SQLALCHEMY_POOL_RECYCLE,
)

# ==========================================================
# Engine do SQLAlchemy
# ==========================================================

engine = create_engine(
    DATABASE_URL,
    echo=SQLALCHEMY_ECHO,
    pool_pre_ping=SQLALCHEMY_POOL_PRE_PING,
    pool_recycle=SQLALCHEMY_POOL_RECYCLE,
    future=True,
)

# ==========================================================
# Fábrica de sessões
# ==========================================================

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False,
)

# ==========================================================
# Classe base para todos os Models
# ==========================================================

Base = declarative_base()

# ==========================================================
# Dependency Injection para FastAPI
# ==========================================================

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ==========================================================
# Criação das tabelas
# (deve ser chamada apenas na inicialização da aplicação)
# ==========================================================

def create_database():
    Base.metadata.create_all(bind=engine)