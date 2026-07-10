from pathlib import Path

from openpyxl import load_workbook
from sqlalchemy.orm import Session

from db import SessionLocal
from database.models import (
    Calibracao,
    NSub,
    NDescendo,
)

# ==========================================================
# CONFIGURAÇÃO
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent
ARQUIVO_EXCEL = BASE_DIR / "data" / "calculo de cales e fundentes 2.xlsx"

ABA = "Página1"

# ---------------- MATRIZ PRINCIPAL ----------------

LINHA_CABECALHO = 1

COLUNA_CUBAGEM = 1          # A
COLUNA_INICIAL = 2          # B
COLUNA_FINAL = 86           # CN

LINHA_INICIAL = 2
LINHA_FINAL = 55

# ---------------- N SUB ----------------

LINHA_NSUB_INICIAL = 57
LINHA_NSUB_FINAL = 71

COLUNA_NSUB_VALOR = 1       # A
COLUNA_NSUB_TON = 2         # B

# ---------------- N DESCENDO ----------------

LINHA_NDESC_INICIAL = 57
LINHA_NDESC_FINAL = 72

COLUNA_NDESC_VALOR = 4      # D
COLUNA_NDESC_TON = 5        # E


# ==========================================================
# FUNÇÕES
# ==========================================================

def numero(valor):
    """
    Converte valores do Excel para float.

    Aceita:
        5.6
        "5,6"
        5
    """

    if valor is None:
        return None

    if isinstance(valor, (int, float)):
        return float(valor)

    texto = str(valor).strip().replace(",", ".")

    try:
        return float(texto)
    except ValueError:
        return None


# ==========================================================
# IMPORTAÇÃO
# ==========================================================

def importar():

    db: Session = SessionLocal()

    print("Abrindo planilha...")

    workbook = load_workbook(
        ARQUIVO_EXCEL,
        data_only=True,
    )

    sheet = workbook[ABA]

    print("Limpando tabelas...")

    db.query(Calibracao).delete()
    db.query(NSub).delete()
    db.query(NDescendo).delete()

    db.commit()

    print("Importando matriz principal...")

    # ======================================================
    # MATRIZ PRINCIPAL
    # ======================================================

    for linha in range(LINHA_INICIAL, LINHA_FINAL + 1):

        cubagem = numero(
            sheet.cell(
                row=linha,
                column=COLUNA_CUBAGEM,
            ).value
        )

        if cubagem is None:
            continue

        for coluna in range(COLUNA_INICIAL, COLUNA_FINAL + 1):

            valor_lateral = numero(
                sheet.cell(
                    row=LINHA_CABECALHO,
                    column=coluna,
                ).value
            )

            if valor_lateral is None:
                continue

            toneladas = sheet.cell(
                row=linha,
                column=coluna,
            ).value

            if toneladas is None:
                continue

            if not isinstance(toneladas, (int, float)):
                continue

            db.add(
                Calibracao(
                    valor_lateral=valor_lateral,
                    cubagem=cubagem,

                    # sempre inteiro
                    toneladas=int(toneladas),
                )
            )

    print("Importando N Sub...")

    # ======================================================
    # N SUB
    # ======================================================

    for linha in range(
        LINHA_NSUB_INICIAL,
        LINHA_NSUB_FINAL + 1,
    ):

        valor = numero(
            sheet.cell(
                row=linha,
                column=COLUNA_NSUB_VALOR,
            ).value
        )

        toneladas = sheet.cell(
            row=linha,
            column=COLUNA_NSUB_TON,
        ).value

        if valor is None:
            continue

        if not isinstance(toneladas, (int, float)):
            continue

        db.add(
            NSub(
                valor_central=valor,
                toneladas=int(toneladas),
            )
        )

    print("Importando N Descendo...")

    # ======================================================
    # N DESCENDO
    # ======================================================

    for linha in range(
        LINHA_NDESC_INICIAL,
        LINHA_NDESC_FINAL + 1,
    ):

        valor = numero(
            sheet.cell(
                row=linha,
                column=COLUNA_NDESC_VALOR,
            ).value
        )

        toneladas = sheet.cell(
            row=linha,
            column=COLUNA_NDESC_TON,
        ).value

        if valor is None:
            continue

        if not isinstance(toneladas, (int, float)):
            continue

        db.add(
            NDescendo(
                valor_lateral=valor,
                toneladas=int(toneladas),
            )
        )

    db.commit()
    db.close()

    print("=" * 50)
    print("IMPORTAÇÃO FINALIZADA COM SUCESSO")
    print("=" * 50)


if __name__ == "__main__":
    importar()