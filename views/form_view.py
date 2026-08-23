"""
views/form_view.py
Vista del formulario (alta/edición de mascotas).
Puede funcionar en modo "alta" (formulario vacío) o modo "edición"
(precargado con los datos de una mascota existente).
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QFormLayout,
    QLabel,
    QLineEdit,
    QHBoxLayout,
    QPushButton,
    QMessageBox,
)
from PySide6.QtCore import Qt

from services import mascota_service


class FormView(QWidget):
    """Vista del formulario para agregar o editar una mascota."""

    def __init__(self):
        super().__init__()

        # [NUEVO] ID de la mascota en edición. None significa modo "alta".
        self.mascota_id = None

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignTop)
        layout.setContentsMargins(24, 16, 24, 16)
        layout.setSpacing(16)

        # ---- Encabezado ----
        self.titulo = QLabel("Formulario de Mascota")  # [MODIFICADO] ahora es self. para poder cambiar el texto
        self.titulo.setAlignment(Qt.AlignCenter)
        self.titulo.setStyleSheet("font-size: 16pt; font-weight: bold;")
        layout.addWidget(self.titulo)

        # ---- Campos del formulario ----
        form_layout = QFormLayout()

        self.input_nombre = QLineEdit()
        self.input_especie = QLineEdit()
        self.input_peso = QLineEdit()

        form_layout.addRow("Nombre:", self.input_nombre)
        form_layout.addRow("Especie:", self.input_especie)
        form_layout.addRow("Peso (kg):", self.input_peso)

        layout.addLayout(form_layout)

        # ---- Botones ----
        botones_layout = QHBoxLayout()

        self.boton_guardar = QPushButton("Guardar")
        self.boton_guardar.clicked.connect(self.guardar)

        # [NUEVO] Botón Eliminar: solo tiene sentido en modo edición
        self.boton_eliminar = QPushButton("Eliminar")
        self.boton_eliminar.clicked.connect(self.eliminar)

        self.boton_cancelar = QPushButton("Cancelar")
        self.boton_cancelar.clicked.connect(self.cancelar)

        botones_layout.addWidget(self.boton_guardar)
        botones_layout.addWidget(self.boton_eliminar)
        botones_layout.addWidget(self.boton_cancelar)

        layout.addLayout(botones_layout)

        self.main_window = None

    def limpiar_formulario(self):
        """Deja los campos del formulario vacíos, listos para un nuevo alta."""
        self.input_nombre.clear()
        self.input_especie.clear()
        self.input_peso.clear()

    # [NUEVO] Prepara el formulario para dar de alta una mascota nueva.
    def modo_alta(self):
        """Configura la vista en modo 'alta': formulario vacío, sin ID asociado."""
        self.mascota_id = None
        self.titulo.setText("Formulario de Mascota")
        self.boton_guardar.setText("Guardar")
        self.boton_eliminar.setVisible(False)  # [NUEVO] no aplica en alta
        self.limpiar_formulario()

    # [NUEVO] Carga y muestra el formulario con los datos de una mascota existente.
    def modo_edicion(self, mascota_id: int):
        """
        Configura la vista en modo 'edición': busca la mascota por ID
        mediante el servicio y precarga sus datos en los campos.
        """
        mascota = mascota_service.obtener_por_id(mascota_id)

        if mascota is None:
            QMessageBox.warning(self, "No encontrada", "La mascota no existe o fue eliminada.")
            if self.main_window:
                self.main_window.mostrar_inicio()
            return

        self.mascota_id = mascota_id
        self.titulo.setText(f"Editar Mascota (ID: {mascota_id})")
        self.boton_guardar.setText("Guardar cambios")
        self.boton_eliminar.setVisible(True)

        self.input_nombre.setText(mascota.nombre)
        self.input_especie.setText(mascota.especie)
        self.input_peso.setText(str(mascota.peso) if mascota.peso is not None else "")

    def guardar(self):
        """Toma los datos ingresados y los envía al servicio: crea una mascota
        nueva si estamos en modo alta, o actualiza la existente si estamos
        en modo edición. Muestra éxito/error y refresca el listado."""
        datos = {
            "nombre": self.input_nombre.text(),
            "especie": self.input_especie.text(),
            "peso": self.input_peso.text(),
        }

        try:
            # [MODIFICADO] Decide entre crear o actualizar según self.mascota_id
            if self.mascota_id is None:
                mascota_service.crear(datos)
                mensaje_exito = "Mascota guardada correctamente."
            else:
                mascota_service.actualizar(self.mascota_id, datos)
                mensaje_exito = "Cambios guardados correctamente."
        except ValueError as error:
            QMessageBox.warning(self, "Datos inválidos", str(error))
            return
        except Exception as error:
            QMessageBox.critical(self, "Error", f"No se pudo guardar la mascota:\n{error}")
            return

        QMessageBox.information(self, "Éxito", mensaje_exito)
        self.modo_alta()

        if self.main_window:
            self.main_window.home_view.cargar_tabla()
            self.main_window.mostrar_inicio()

    def eliminar(self):
        """Pide confirmación al usuario y, si acepta, elimina la mascota
        mediante el servicio, refresca el listado y vuelve a Inicio."""
        respuesta = QMessageBox.question(
            self,
            "Confirmar eliminación",
            "¿Seguro que querés eliminar esta mascota? Esta acción no se puede deshacer.",
            QMessageBox.Yes | QMessageBox.No,
        )

        if respuesta != QMessageBox.Yes:
            return

        try:
            mascota_service.eliminar(self.mascota_id)
        except ValueError as error:
            QMessageBox.warning(self, "Error", str(error))
            return
        except Exception as error:
            QMessageBox.critical(self, "Error", f"No se pudo eliminar la mascota:\n{error}")
            return

        QMessageBox.information(self, "Éxito", "Mascota eliminada correctamente.")
        self.modo_alta()

        if self.main_window:
            self.main_window.home_view.cargar_tabla()
            self.main_window.mostrar_inicio()

    def cancelar(self):
        """Descarta los datos ingresados y vuelve a la vista de Inicio."""
        self.modo_alta()
        if self.main_window:
            self.main_window.mostrar_inicio()
