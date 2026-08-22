"""
database.py
Configura la conexión a MySQL usando SQLAlchemy.
Carga las credenciales desde el archivo .env, construye el engine,
la fábrica de sesiones (Session) y la clase base declarativa (Base)
que usarán los modelos.
"""

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base

# Cargar variables de entorno desde el archivo .env
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# Construir la URL de conexión para MySQL usando el driver PyMySQL
DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# Motor de conexión (engine): administra el pool de conexiones a la BD
engine = create_engine(DATABASE_URL)

# Fábrica de sesiones: cada Session() representa una conversación con la BD
Session = sessionmaker(bind=engine)

# Clase base declarativa: de ella heredarán todos los modelos (tablas)
Base = declarative_base()

def probar_conexion():
    """
    Abre una conexión de prueba contra la base de datos y muestra
    un mensaje de éxito (incluyendo el objeto de conexión) o de error.
    No ejecuta ninguna sentencia SQL, solo valida que se puede conectar.
    """
    try:
        conexion = engine.connect()
        print(f"✅ Conexión exitosa: {conexion}")
        conexion.close()
    except Exception as error:
        print(f"❌ Error al conectar con la base de datos: {error}")

if __name__ == "__main__":
    probar_conexion()
