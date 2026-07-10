from pydantic import BaseModel, Field


class CalculoRequest(BaseModel):
    silo: int = Field(
        ...,
        ge=7,
        le=10,
        description="Número do silo"
    )

    valor_lateral: float = Field(
        ...,
        description="Valor informado na medição lateral (N90)"
    )

    valor_central: float = Field(
        ...,
        description="Valor informado na medição central (O90)"
    )


class CalculoResponse(BaseModel):
    silo: int

    valor_lateral: float

    valor_central: float

    cubagem: float

    toneladas: float | str