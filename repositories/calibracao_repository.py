from sqlalchemy.orm import Session

from database.models import (
    Calibracao,
    NSub,
    NDescendo,
)


class CalibracaoRepository:

    def __init__(self, db: Session):
        self.db = db

    # ======================================================
    # TABELA PRINCIPAL
    # ======================================================

    def buscar_calibracao(
        self,
        valor_lateral: float,
        cubagem: float,
    ):

        return (
            self.db.query(Calibracao)
            .filter(
                Calibracao.valor_lateral == valor_lateral,
                Calibracao.cubagem == cubagem,
            )
            .first()
        )

    # ======================================================
    # N SUBINDO
    # ======================================================

    def buscar_n_sub(
        self,
        valor_central: float,
    ):

        return (
            self.db.query(NSub)
            .filter(
                NSub.valor_central == valor_central
            )
            .first()
        )

    # ======================================================
    # N DESCENDO
    # ======================================================

    def buscar_n_descendo(
        self,
        valor_lateral: float,
    ):

        return (
            self.db.query(NDescendo)
            .filter(
                NDescendo.valor_lateral == valor_lateral
            )
            .first()
        )