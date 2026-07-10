import os
import sys

import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from backend.db import SessionLocal, engine
from models import Base
from models import Silo
from models import Calibracao
from models import NSub
from models import NDescendo


EXCEL_FILE = os.path.join(
    BASE_DIR,
    "data",
    "calculo de cales e fundentes 2.xlsx"
)

# Linhas do Excel que NÃO pertencem à matriz
LINHAS_IGNORADAS = {
    4,
    6,
    25,
    26,
    27,
    29,
    30,
    31
}


def limpar_banco(db):

    db.query(Calibracao).delete()
    db.query(NSub).delete()
    db.query(NDescendo).delete()
    db.query(Silo).delete()

    db.commit()


def criar_silos(db):

    db.add_all([
        Silo(id=7, nome="Silo 7"),
        Silo(id=8, nome="Silo 8"),
        Silo(id=9, nome="Silo 9"),
        Silo(id=10, nome="Silo 10")
    ])

    db.commit()


def importar_tabela_principal(db, aba, silo):

    print(f"Importando {aba}...")

    df = pd.read_excel(
        EXCEL_FILE,
        sheet_name=aba,
        header=None,
        engine="openpyxl"
    )

    #
    # Linha 5 (Excel)
    # H5:CN5
    #

    cubagens = []

    for coluna in range(7, 92):

        valor = df.iloc[4, coluna]

        cubagens.append(valor)

    #
    # F7:F66
    #

    for linha_excel in range(7, 67):

        if linha_excel in LINHAS_IGNORADAS:
            continue

        linha = linha_excel - 1

        valor_lateral = df.iloc[linha, 5]

        if pd.isna(valor_lateral):
            continue

        for coluna in range(7, 92):

            cubagem = cubagens[coluna - 7]

            toneladas = df.iloc[linha, coluna]

            if (
                pd.isna(cubagem)
                or
                pd.isna(toneladas)
            ):
                continue

            registro = Calibracao(

                silo_id=silo,

                valor_lateral=float(valor_lateral),

                cubagem=float(cubagem),

                toneladas=float(toneladas)

            )

            db.add(registro)

    db.commit()


def importar_n_sub(db):

    df = pd.read_excel(
        EXCEL_FILE,
        sheet_name="Planilha 7",
        header=None,
        engine="openpyxl"
    )

    #
    # F69:H85
    #

    for linha in range(68, 85):

        valor = df.iloc[linha, 5]
        toneladas = df.iloc[linha, 7]

        # Ignora células vazias
        if pd.isna(valor) or pd.isna(toneladas):
            continue

        # Ignora textos como "m", "m/m", etc.
        try:
            valor = float(valor)
            toneladas = float(toneladas)
        except (ValueError, TypeError):
            continue

        db.add(
            NSub(
                valor_central=valor,
                toneladas=toneladas
            )
        )

    db.commit()


def importar_n_descendo(db):

    df = pd.read_excel(
        EXCEL_FILE,
        sheet_name="Planilha 7",
        header=None,
        engine="openpyxl"
    )

    #
    # I71:J86
    #

    for linha in range(70, 86):

        valor_lateral = df.iloc[linha, 8]

        toneladas = df.iloc[linha, 9]

        if (
            pd.isna(valor_lateral)
            or
            pd.isna(toneladas)
        ):
            continue

        db.add(

            NDescendo(

                valor_lateral=float(valor_lateral),

                toneladas=float(toneladas)

            )

        )

    db.commit()


def main():

    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:

        limpar_banco(db)

        criar_silos(db)

        importar_tabela_principal(
            db,
            "Planilha 7",
            7
        )

        importar_tabela_principal(
            db,
            "Planilha 8",
            8
        )

        importar_tabela_principal(
            db,
            "Planilha 9",
            9
        )

        importar_tabela_principal(
            db,
            "Planilha 10",
            10
        )

        importar_n_sub(db)

        importar_n_descendo(db)

        print()
        print("======================================")
        print("IMPORTAÇÃO FINALIZADA COM SUCESSO")
        print("======================================")

    finally:

        db.close()


if __name__ == "__main__":
    main()