"""
views/home_view.py
Vista principal (Inicio): muestra el encabezado y la tabla
con el listado de mascotas registradas.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QSizePolicy,
    QTableView,
    QHeaderView,
)
from PySide6.QtGui import QStandardItemModel, QStandardItem
from PySide6.QtCore import Qt

from services import mascota_service

class HomeView(QWidget):
    """
    Widget principal del listado de mascotas.
    Contiene el encabezado (título + subtítulo) y la tabla con los datos.
    """

    def __init__(self):
        super().__init__()

        # Layout principal: alineado arriba, sin empujar contenido al fondo
        main_layout = QVBoxLayout(self)
        main_layout.setAlignment(Qt.AlignTop)
        main_layout.setContentsMargins(24, 16, 24, 16)
        main_layout.setSpacing(12)

        # ---- Encabezado ----
        titulo = QLabel("🐾 PySide Mascotas")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet("font-size: 20pt; font-weight: bold;")

        subtitulo = QLabel("Sistema de Adopción de Mascotas")
        subtitulo.setAlignment(Qt.AlignCenter)

        main_layout.addWidget(titulo)
        main_layout.addWidget(subtitulo)

        # ---- Tabla de mascotas ----
        self.tabla = QTableView()
        self.tabla.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.tabla.verticalHeader().setVisible(False)
        self.tabla.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.tabla.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.tabla.setStyleSheet("QTableView { border: none; }")
        self.tabla.setFrameShape(QTableView.NoFrame)

        main_layout.addWidget(self.tabla)

        self.cargar_tabla()

    def cargar_tabla(self):
        """Consulta las mascotas mediante el servicio y llena el modelo del QTableView."""
        mascotas = mascota_service.obtener_todos()

        modelo = QStandardItemModel()
        modelo.setHorizontalHeaderLabels(["ID", "Nombre", "Especie", "Peso (kg)"])

        for mascota in mascotas:
            fila = [
                QStandardItem(str(mascota.id)),
                QStandardItem(mascota.nombre),
                QStandardItem(mascota.especie),
                QStandardItem(str(mascota.peso)),
            ]
            for item in fila:
                item.setEditable(False)
            modelo.appendRow(fila)

        self.tabla.setModel(modelo)

        header = self.tabla.horizontalHeader()
        for i in range(modelo.columnCount()):
            header.setSectionResizeMode(i, QHeaderView.Stretch)
