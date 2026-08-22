"""
app.py
Punto de entrada de la aplicación PySide Mascotas.
Configura la QApplication, aplica el tema oscuro (QDarkStyle)
y ensambla la ventana principal con la vista de Inicio.
"""

import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QSizePolicy
import qdarkstyle

from views.home_view import HomeView


class MainWindow(QMainWindow):
    """Ventana principal de la aplicación."""

    def __init__(self):
        super().__init__()

        self.setWindowTitle("🐾 PySide Mascotas")
        self.resize(1280, 720)

        # La vista de Inicio se usa como widget central
        home_view = HomeView()
        home_view.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.setCentralWidget(home_view)


def main():
    """Inicializa la aplicación, aplica el tema oscuro y muestra la ventana."""
    app = QApplication(sys.argv)
    app.setStyleSheet(qdarkstyle.load_stylesheet(qt_api="pyside6"))

    ventana = MainWindow()
    ventana.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
