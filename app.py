"""
app.py
Punto de entrada de la aplicación PySide Mascotas.
Configura la QApplication, aplica el tema oscuro (QDarkStyle),
arma la navegación (toolbar + QStackedWidget) entre Inicio y Formulario.
"""

import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QStackedWidget, QSizePolicy
from PySide6.QtGui import QAction
import qdarkstyle

from views.home_view import HomeView
from views.form_view import FormView

class MainWindow(QMainWindow):
    """Ventana principal de la aplicación, con navegación entre vistas."""

    def __init__(self):
        super().__init__()

        self.setWindowTitle("🐾 PySide Mascotas")
        self.resize(1280, 720)

        # [NUEVO] QStackedWidget: contenedor que permite alternar entre vistas
        # sin destruirlas ni abrir ventanas nuevas
        self.stack = QStackedWidget()
        self.stack.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.setCentralWidget(self.stack)

        # Instanciar las vistas y agregarlas al stack
        self.home_view = HomeView()
        self.form_view = FormView()

        self.stack.addWidget(self.home_view)   # índice 0
        self.stack.addWidget(self.form_view)   # índice 1

        self.form_view.main_window = self
        self.home_view.main_window = self

        # [NUEVO] Toolbar con acciones de navegación
        self.crear_toolbar()

    def crear_toolbar(self):
        """Crea la barra de herramientas con las acciones Inicio y Agregar Mascota."""
        toolbar = self.addToolBar("Navegación")

        accion_inicio = QAction("🏠 Inicio", self)
        accion_inicio.triggered.connect(self.mostrar_inicio)
        toolbar.addAction(accion_inicio)

        accion_agregar = QAction("➕ Agregar Mascota", self)
        accion_agregar.triggered.connect(self.mostrar_formulario)
        toolbar.addAction(accion_agregar)

    def mostrar_inicio(self):
        """Cambia el widget visible del stack a la vista de Inicio."""
        self.stack.setCurrentWidget(self.home_view)

    def mostrar_formulario(self):
        """Cambia el widget visible del stack a la vista de Formulario."""
        self.stack.setCurrentWidget(self.form_view)

    def editar_mascota(self, mascota_id: int):
        """Navega al formulario y lo precarga con los datos de la mascota indicada."""
        self.form_view.modo_edicion(mascota_id)  # [MODIFICADO]
        self.mostrar_formulario()

    def agregar_mascota(self):
        """Navega al formulario en modo alta (vacío), sin ID asociado."""
        self.form_view.modo_alta()
        self.mostrar_formulario()

def main():
    """Inicializa la aplicación, aplica el tema oscuro y muestra la ventana."""
    app = QApplication(sys.argv)
    app.setStyleSheet(qdarkstyle.load_stylesheet(qt_api="pyside6"))

    ventana = MainWindow()
    ventana.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
