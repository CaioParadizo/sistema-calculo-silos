from typing import Union

from pydantic import BaseModel, Field


# ==========================================================
# REQUEST
# ==========================================================

class CalculoRequest(BaseModel):

    silo: int = Field(
        ...,
        ge=7,
        le=10,
        description="Silo (7, 8, 9 ou 10)"
    )

    valor_lateral: float = Field(
        ...,
        ge=0,
        description="Valor da medição lateral (m)"
    )

    valor_central: float = Field(
        ...,
        ge=0,
        description="Valor da medição central (m)"
    )


# ==========================================================
# RESPONSE
# ==========================================================

class CalculoResponse(BaseModel):

    silo: int

    valor_lateral: float

    valor_central: float

    cubagem: float | None

    toneladas: Union[int, str]

    class Config:
        from_attributes = True