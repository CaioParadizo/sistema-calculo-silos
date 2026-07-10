from enum import Enum


class TipoConsulta(Enum):
    CALIBRACAO = "calibracao"
    N_SUB = "n_sub"
    N_DESCENDO = "n_descendo"
    SEM_MEDICAO = "sem_medicao"
    SILO_CHEIO = "silo_cheio"
    ERRO = "erro"


class Calculadora:

    LIMITE_MINIMO = -3.5
    LIMITE_MAXIMO = 1.8
    SILO_CHEIO = 5.61

    def __init__(
        self,
        valor_lateral: float,
        valor_central: float,
    ):

        self.valor_lateral = valor_lateral
        self.valor_central = valor_central

        self.cubagem = round(
            valor_lateral - valor_central,
            2,
        )

    # ======================================================
    # TIPO DE CONSULTA
    # ======================================================

    def tipo_consulta(self) -> TipoConsulta:

        # ----------------------------------------------
        # Sem medição
        # ----------------------------------------------

        if (
            self.valor_lateral == 0
            and
            self.valor_central == 0
        ):
            return TipoConsulta.SEM_MEDICAO

        # ----------------------------------------------
        # Silo cheio
        # ----------------------------------------------

        if self.valor_lateral < self.SILO_CHEIO:
            return TipoConsulta.SILO_CHEIO

        # ----------------------------------------------
        # Tabela principal
        # ----------------------------------------------

        if (
            self.LIMITE_MINIMO
            <= self.cubagem
            <= self.LIMITE_MAXIMO
        ):
            return TipoConsulta.CALIBRACAO

        # ----------------------------------------------
        # Add Cases
        # ----------------------------------------------

        if self.valor_lateral > self.valor_central:
            return TipoConsulta.N_DESCENDO

        if self.valor_central > self.valor_lateral:
            return TipoConsulta.N_SUB

        return TipoConsulta.ERRO