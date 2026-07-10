from sqlalchemy.orm import Session

from models import Calibracao
from models import NDescendo
from models import NSub


class CalibracaoRepository:

    def __init__(self, db: Session):
        self.db = db

    def buscar_calibracao(
        self,
        silo_id: int,
        valor_lateral: float,
        cubagem: float
    ):

        return (
            self.db.query(Calibracao)
            .filter(
                Calibracao.silo_id == silo_id,
                Calibracao.valor_lateral == valor_lateral,
                Calibracao.cubagem == cubagem
            )
            .first()
        )

    def buscar_n_descendo(
        self,
        valor_lateral: float
    ):

        """
        Equivalente ao PROCV da tabela N Descendo.

        Excel:
        =VLOOKUP(N90;I71:J86;2;1)
        """

        return (
            self.db.query(NDescendo)
            .filter(
                NDescendo.valor_lateral <= valor_lateral
            )
            .order_by(
                NDescendo.valor_lateral.desc()
            )
            .first()
        )

    def buscar_n_sub(
        self,
        valor_central: float
    ):

        """
        Equivalente ao PROCV da tabela N Sub.

        Excel:
        =VLOOKUP(O90;F71:H85;3;1)
        """

        return (
            self.db.query(NSub)
            .filter(
                NSub.valor_central <= valor_central
            )
            .order_by(
                NSub.valor_central.desc()
            )
            .first()
        )

    def inserir_calibracao(
        self,
        silo_id: int,
        valor_lateral: float,
        cubagem: float,
        toneladas: float
    ):

        registro = Calibracao(
            silo_id=silo_id,
            valor_lateral=valor_lateral,
            cubagem=cubagem,
            toneladas=toneladas
        )

        self.db.add(registro)

    def salvar(self):
        self.db.commit()