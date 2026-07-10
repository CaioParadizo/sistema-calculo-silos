from pathlib import Path
from dotenv import load_dotenv
import os

# ==========================================================
# Diretório raiz do projeto
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent

# ==========================================================
# Carrega variáveis do .env
# ==========================================================

load_dotenv(BASE_DIR / ".env")

# ==========================================================
# Aplicação
# ==========================================================

APP_NAME = "Sistema de Silos"
APP_VERSION = "2.0.0"

# ==========================================================
# Banco de Dados MySQL
# ==========================================================

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_NAME = os.getenv("DB_NAME", "silos")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# ==========================================================
# Configurações do SQLAlchemy
# ==========================================================

SQLALCHEMY_ECHO = False
SQLALCHEMY_POOL_PRE_PING = True
SQLALCHEMY_POOL_RECYCLE = 3600
print(DATABASE_URL)