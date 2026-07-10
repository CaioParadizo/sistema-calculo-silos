from decimal import Decimal

from sqlalchemy.orm import Session
from fastapi import HTTPException

from database.models import ResultadoMedicao
from repositories.calibracao_repository import CalibracaoRepository
from services.calculadora import (
    Calculadora,
    TipoConsulta,
)


class CalculoService:

    def __init__(self, db: Session):

        self.db = db
        self.repository = CalibracaoRepository(db)

    # ======================================================
    # SALVAR HISTÓRICO
    # ======================================================

    def salvar_historico(
        self,
        silo: int,
        valor_lateral: float,
        valor_central: float,
        cubagem: float,
        toneladas: int,
    ):

        historico = ResultadoMedicao(

            silo=silo,

            valor_lateral=Decimal(str(valor_lateral)),

            valor_central=Decimal(str(valor_central)),

            cubagem=Decimal(str(cubagem)),

            toneladas=toneladas,
        )

        self.db.add(historico)
        self.db.commit()

    # ======================================================
    # CALCULAR
    # ======================================================

    def calcular(
        self,
        silo: int,
        valor_lateral: float,
        valor_central: float,
    ):

        if silo not in (7, 8, 9, 10):
            raise HTTPException(
                status_code=400,
                detail="Silo inválido. Utilize 7, 8, 9 ou 10."
            )

        calculadora = Calculadora(
            valor_lateral,
            valor_central,
        )

        tipo = calculadora.tipo_consulta()

        # ==========================================
        # SEM MEDIÇÃO
        # ==========================================

        if tipo == TipoConsulta.SEM_MEDICAO:

            return {

                "silo": silo,

                "valor_lateral": valor_lateral,

                "valor_central": valor_central,

                "cubagem": None,

                "toneladas": "SEM MEDIÇÃO",
            }

        # ==========================================
        # SILO CHEIO
        # ==========================================

        if tipo == TipoConsulta.SILO_CHEIO:

            return {

                "silo": silo,

                "valor_lateral": valor_lateral,

                "valor_central": valor_central,

                "cubagem": None,

                "toneladas": (
                    "MAIS QUE 1160t\n"
                    "SILO CHEIO\n"
                    "REALIZAR CÁLCULO MANUAL"
                ),
            }

        # ==========================================
        # CONSULTA
        # ==========================================

        resultado = None

        if tipo == TipoConsulta.CALIBRACAO:

            resultado = self.repository.buscar_calibracao(
                valor_lateral,
                calculadora.cubagem,
            )

        elif tipo == TipoConsulta.N_SUB:

            resultado = self.repository.buscar_n_sub(
                valor_central,
            )

        elif tipo == TipoConsulta.N_DESCENDO:

            resultado = self.repository.buscar_n_descendo(
                valor_lateral,
            )

        # ==========================================
        # NÃO ENCONTROU
        # ==========================================

        if resultado is None:

            return {

                "silo": silo,

                "valor_lateral": valor_lateral,

                "valor_central": valor_central,

                "cubagem": calculadora.cubagem,

                "toneladas": (
                    "ERRO\n"
                    "REALIZAR CÁLCULO MANUAL"
                ),
            }

        toneladas = int(resultado.toneladas)

        # ==========================================
        # HISTÓRICO
        # ==========================================

        self.salvar_historico(

            silo=silo,

            valor_lateral=valor_lateral,

            valor_central=valor_central,

            cubagem=calculadora.cubagem,

            toneladas=toneladas,
        )

        # ==========================================
        # RETORNO
        # ==========================================

        return {

            "silo": silo,

            "valor_lateral": valor_lateral,

            "valor_central": valor_central,

            "cubagem": calculadora.cubagem,

            "toneladas": toneladas,
        }