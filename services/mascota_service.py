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

def crear(datos: dict):
    """
    Crea una nueva mascota en la base de datos.
    'datos' debe contener las claves: nombre, especie, peso.
    Valida que nombre y especie no estén vacíos, y que peso sea numérico.
    Lanza ValueError si alguna validación falla.
    """
    nombre = (datos.get("nombre") or "").strip()
    especie = (datos.get("especie") or "").strip()
    peso_raw = (datos.get("peso") or "").strip()

    if not nombre:
        raise ValueError("El nombre es obligatorio.")
    if not especie:
        raise ValueError("La especie es obligatoria.")

    try:
        peso = float(peso_raw) if peso_raw else None
    except ValueError:
        raise ValueError("El peso debe ser un número válido.")

    session = Session()
    try:
        nueva_mascota = Mascota(nombre=nombre, especie=especie, peso=peso)
        session.add(nueva_mascota)
        session.commit()
    finally:
        session.close()

def obtener_por_id(mascota_id: int):
    """
    Busca y devuelve la mascota cuyo ID coincide con el indicado.
    Devuelve None si no existe ninguna mascota con ese ID.
    """
    session = Session()
    try:
        mascota = session.query(Mascota).filter(Mascota.id == mascota_id).first()
        return mascota
    finally:
        session.close()

def actualizar(mascota_id: int, datos: dict):
    """
    Actualiza nombre, especie y peso de la mascota indicada.
    Valida los datos igual que crear(). Lanza ValueError si son inválidos,
    o si no existe ninguna mascota con ese ID.
    """
    nombre = (datos.get("nombre") or "").strip()
    especie = (datos.get("especie") or "").strip()
    peso_texto = (datos.get("peso") or "").strip()

    if not nombre:
        raise ValueError("El nombre es obligatorio.")
    if not especie:
        raise ValueError("La especie es obligatoria.")

    try:
        peso = float(peso_texto) if peso_texto else None
    except ValueError:
        raise ValueError("El peso debe ser un número válido.")

    session = Session()
    try:
        mascota = session.query(Mascota).filter(Mascota.id == mascota_id).first()
        if mascota is None:
            raise ValueError(f"No existe una mascota con ID {mascota_id}.")

        mascota.nombre = nombre
        mascota.especie = especie
        mascota.peso = peso
        session.commit()
    finally:
        session.close()

def eliminar(mascota_id: int):
    """
    Elimina la mascota con el ID indicado.
    Lanza ValueError si no existe ninguna mascota con ese ID.
    """
    session = Session()
    try:
        mascota = session.query(Mascota).filter(Mascota.id == mascota_id).first()
        if mascota is None:
            raise ValueError(f"No existe una mascota con ID {mascota_id}.")

        session.delete(mascota)
        session.commit()
    finally:
        session.close()
