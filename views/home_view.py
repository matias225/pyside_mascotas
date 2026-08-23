"""
views/home_view.py
Vista principal (Inicio): muestra el encabezado y la tabla
con el listado de mascotas registradas. Permite iniciar la
edición de una mascota haciendo doble clic sobre su fila.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QSizePolicy,
    QTableView,
    QHeaderView,
    QMessageBox,
)
from PySide6.QtGui import QStandardItemModel, QStandardItem
from PySide6.QtCore import Qt

from services import mascota_service


class HomeView(QWidget):
    """
    Widget principal del listado de mascotas.
    Contiene el encabezado (título + subtítulo) y la tabla con los datos.
    La tabla es de solo lectura; la edición se dispara por doble clic.
    """

    def __init__(self):
        super().__init__()

        # Referencia a la ventana principal, para navegar al formulario de edición.
        # Se asigna desde afuera (app.py) luego de instanciar esta vista.
        self.main_window = None  # [NUEVO]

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

        # [NUEVO] Tabla de solo lectura: no se puede editar directamente en celdas
        self.tabla.setEditTriggers(QTableView.NoEditTriggers)

        # [NUEVO] Detectar doble clic sobre una fila para iniciar edición
        self.tabla.doubleClicked.connect(self.al_hacer_doble_clic)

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

    # [NUEVO] Maneja el doble clic sobre una fila de la tabla
    def al_hacer_doble_clic(self, index):
        """
        Obtiene el ID de la mascota seleccionada (columna 0 de la fila)
        y lo envía al formulario mediante el callback de edición.
        Por ahora, solo muestra el ID en un QMessageBox como confirmación visual.
        """
        fila = index.row()
        modelo = self.tabla.model()
        mascota_id = modelo.item(fila, 0).text()

        # Confirmación visual temporal: se reemplazará por la navegación
        # real al formulario precargado en la Fase 13.
        QMessageBox.information(
            self, "Editar mascota", f"Vas a editar la mascota con ID: {mascota_id}"
        )

        if self.main_window:
            self.main_window.editar_mascota(int(mascota_id))
