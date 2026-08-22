"""
models/mascota.py
Modelo de datos para la tabla 'mascotas'.
Representa a cada mascota disponible para adopción en el refugio.
"""

from sqlalchemy import Column, Integer, String, Numeric
from database import Base

class Mascota(Base):
    """
    Modelo ORM de la tabla 'mascotas'.
    Campos:
        id: identificador único autoincremental.
        nombre: nombre de la mascota.
        especie: especie (perro, gato, ave, etc.).
        peso: peso en kilogramos, permite decimales.
    """

    __tablename__ = "mascotas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    especie = Column(String(50), nullable=False)
    peso = Column(Numeric(5, 2), nullable=True)

    def __repr__(self):
        return f"<Mascota(id={self.id}, nombre='{self.nombre}', especie='{self.especie}', peso={self.peso})>"
