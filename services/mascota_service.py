"""
services/mascota_service.py
Capa de servicio: encapsula el acceso a datos de la entidad Mascota.
"""

from database import Session
from models.mascota import Mascota

def obtener_todos():
    """Consulta y devuelve todas las mascotas registradas en la base de datos."""
    session = Session()
    try:
        mascotas = session.query(Mascota).all()
        return mascotas
    finally:
        session.close()
        