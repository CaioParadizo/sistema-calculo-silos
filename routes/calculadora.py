from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from schemas import (
    CalculoRequest,
    CalculoResponse,
)

from db import get_db
from services.calculo_service import CalculoService

router = APIRouter(
    prefix="/calculadora",
    tags=["Calculadora"],
)


# ==========================================================
# REQUEST
# ==========================================================

class CalculoRequest(BaseModel):
    silo: int
    valor_lateral: float
    valor_central: float


# ==========================================================
# RESPONSE
# ==========================================================

class CalculoResponse(BaseModel):
    silo: int
    valor_lateral: float
    valor_central: float
    cubagem: float | None
    toneladas: int | str


# ==========================================================
# CALCULAR
# ==========================================================

@router.post(
    "/calcular",
    response_model=CalculoResponse,
)
def calcular(
    request: CalculoRequest,
    db: Session = Depends(get_db),
):

    service = CalculoService(db)

    return service.calcular(
        silo=request.silo,
        valor_lateral=request.valor_lateral,
        valor_central=request.valor_central,
    )