import sys

import  PyQt6.QtCore
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QGroupBox, QLabel, QLineEdit, QApplication, QHBoxLayout, \
    QComboBox, QSlider, QPushButton, QListWidget
import PyQt6


class ventanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("FORMULARIO AVANZADO")
        self.setGeometry(100, 100, 500, 500)

        # Widget central y main layout
        widget_central = QWidget()
        self.setCentralWidget(widget_central)
        layout_principal = QVBoxLayout(widget_central)

        # PANEL DE ENTRADA DE DATOS (GROUPBOX PARA AGRUPAR)
        self.input_group = QGroupBox("ENTRADA DE DATOS")
        self.layout_input_group = QVBoxLayout(self.input_group)

        # Elementos del groupbox
        # Entrada d texto
        self.lbl_tarea = QLabel("NOMBRE DE LA TAREA")
        self.tarea_input = QLineEdit()
        self.layout_input_group.addWidget(self.lbl_tarea)
        self.layout_input_group.addWidget(self.tarea_input)
        # Paanel desplegable(selector)
        layout_selector = QHBoxLayout()
        layout_selector.addWidget(QLabel("Prioridad:"))
        self.prioridad_combo = QComboBox()
        self.prioridad_combo.addItems(["Alta", "Media", "Manlet"])
        layout_selector.addWidget(self.prioridad_combo)
        layout_selector.addStretch()

        # QSlider
        layout_selector.addWidget(QLabel("Tiempo Estimado"))
        self.slider_tiempo = QSlider(Qt.Orientation.Horizontal)
        self.slider_tiempo.setMinimum(1)
        self.slider_tiempo.setMaximum(100)
        self.slider_tiempo.setValue(50)

        self.label_tiempo = QLabel(f"{self.slider_tiempo.value()}h")
        # ancho de label
        self.label_tiempo.setFixedWidth(30)

        # añadimos label y slider al layout del selector
        layout_selector.addWidget(self.label_tiempo)
        layout_selector.addWidget(self.slider_tiempo)

        layout_principal.addLayout(layout_selector)

        # Boton de añadir y mensaje de texto
        self.btn_añadir = QPushButton("Añadir")
        self.layout_input_group.addWidget(self.btn_añadir)

        layout_principal.addWidget(self.input_group)

        # Panel de lsita
        layout_principal.addWidget(QLabel("tareas del proyecto: "))
        self.list_proyectos = QListWidget()
        layout_principal.addWidget(self.list_proyectos)

        self.btn_eliminar = QPushButton("Eliminar tarea")
        layout_principal.addWidget(self.btn_eliminar)

        # Conexiones

        # Slider
        self.slider_tiempo.valueChanged.connect(self.actualizar_tiempo)

        # Botones
        self.btn_añadir.clicked.connect(self.añadir_tarea)
        self.tarea_input.returnPressed.connect(self.añadir_tarea)
        self.btn_eliminar.clicked.connect(self.eliminar_tarea)

        # Slots

    def actualizar_tiempo(self, tiempo):
        self.label_tiempo.setText(f"{tiempo}h")

    def añadir_tarea(self):
        nombre_tarea = self.tarea_input.text().strip()
        if not nombre_tarea:
            return
        # Obtener valores de los controles avanzados
        prioridad = self.prioridad_combo.currentText()
        tiempo = self.slider_tiempo.value()

        item_final = f"[{prioridad}] Tarea: {nombre_tarea} ({tiempo} horas)"
        self.list_proyecto.addItem(item_final)

        # Limpiar formulario
        self.tarea_input.clear()
        self.slider_tiempo.setValue(10)
        self.combo_prioridad.setCurrentIndex(0)
        self.input_tarea.setFocus()

    def eliminar_tarea(self):
        items_eliminar = self.list_proyectos.selectedItems()

        if not items_eliminar:
            return

        for item in items_eliminar:
            self.list_proyectos.takeItem(self.list_proyectos.row(item))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    vp = ventanaPrincipal()
    vp.show()

    sys.exit(app.exec())
