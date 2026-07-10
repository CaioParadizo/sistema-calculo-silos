from fastapi import FastAPI

from config import APP_NAME, APP_VERSION
from db import create_database

# Importa os models para que o SQLAlchemy registre as tabelas
from database import models

# Importa as rotas
from routes.calculadora import router as calculadora_router


# ==========================================================
# Inicialização da aplicação
# ==========================================================

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="API para cálculo de tonelagem dos silos",
)

# ==========================================================
# Criação das tabelas
# ==========================================================

@app.on_event("startup")
def startup():

    create_database()


# ==========================================================
# Rotas
# ==========================================================

app.include_router(calculadora_router)


# ==========================================================
# Health Check
# ==========================================================

@app.get("/", tags=["Sistema"])
def home():

    return {
        "status": "online",
        "aplicacao": APP_NAME,
        "versao": APP_VERSION,
    }


@app.get("/health", tags=["Sistema"])
def health():

    return {
        "status": "ok"
    }