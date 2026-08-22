"""
migrate.py
Automatiza el proceso de migración con Alembic:
- Carga las variables de entorno.
- Limpia una versión huérfana de alembic_version si existiera.
- Genera una revisión autogenerada.
- Aplica la migración (upgrade head).
"""

import os
from dotenv import load_dotenv
from alembic.config import Config
from alembic import command
from sqlalchemy import create_engine, text

# Cargar variables de entorno
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = (f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

def limpiar_version_huerfana():
    """
    Verifica si existe una fila en 'alembic_version' que no corresponda
    a ningún script de migración real, y la elimina para evitar errores
    de 'Can't locate revision identified by ...'.
    """
    engine = create_engine(DATABASE_URL)
    with engine.connect() as conexion:
        try:
            resultado = conexion.execute(text("SELECT version_num FROM alembic_version"))
            fila = resultado.fetchone()
            if fila:
                version_num = fila[0]
                ruta_versions = os.path.join("alembic", "versions")
                archivos = os.listdir(ruta_versions) if os.path.exists(ruta_versions) else []
                existe = any(version_num in archivo for archivo in archivos)
                if not existe:
                    print(f"⚠️ Versión huérfana detectada ({version_num}), limpiando...")
                    conexion.execute(text("DELETE FROM alembic_version"))
                    conexion.commit()
        except Exception:
            # La tabla alembic_version aún no existe, no hay nada que limpiar
            pass

def ejecutar_migracion():
    """Genera una revisión autogenerada y aplica la migración a la base de datos."""
    alembic_cfg = Config("alembic.ini")

    print("🔍 Generando revisión autogenerada...")
    command.revision(alembic_cfg, autogenerate=True, message="auto migration")

    print("🚀 Aplicando migración (upgrade head)...")
    command.upgrade(alembic_cfg, "head")

    print("✅ Migración completada.")

if __name__ == "__main__":
    limpiar_version_huerfana()
    ejecutar_migracion()
