import sys

import PyQt6.QtCore
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QFormLayout, QLineEdit, QTextEdit, QPushButton, QLabel, \
    QApplication


class pequeñoFormulario(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("FORMULARIO PEQUEÑO")
        self.setGeometry(0, 0, 500, 500)

        # Layout principal y widget central
        widget_central = QWidget()
        self.setCentralWidget(widget_central)
        self.layout_principal = QVBoxLayout(widget_central)
        # Form layout y form widget
        widget_formulario = QWidget()
        self.layout_formulario = QFormLayout(widget_formulario)
        # Elementos del formulario
        self.nombre = QLineEdit()
        self.mensaje = QTextEdit()
        # Añadimos los elementos al formulario
        self.layout_formulario.addRow("Nombre", self.nombre)
        self.layout_formulario.addRow("Mensaje", self.mensaje)
        # Elementos del main widget
        self.btnEnviar = QPushButton("Enviar")
        self.lblEstado = QLabel("Estado")
        self.lblEstado.setAlignment(Qt.AlignmentFlag.AlignCenter)
        # añadimos t odo al qwidget
        self.layout_principal.addWidget(widget_formulario)
        self.layout_principal.addWidget(self.btnEnviar)
        self.layout_principal.addWidget(self.lblEstado)
        # Conexion

        self.btnEnviar.clicked.connect(self.funcion_btnEnviar)
        # funcion boton

    def funcion_btnEnviar(self):
        nombre = self.nombre.text().strip()
        mensaje = self.mensaje.toPlainText().strip()

        if nombre:
            self.lblEstado.setText(f"HENLO {nombre} tu mensaje es {len(mensaje)} de largo")
            self.lblEstado.setStyleSheet("background-color : green;")
        else:
            self.lblEstado.setText("NOOOOOOOOOOOOOOOOOOO")
            self.lblEstado.setStyleSheet("background-color : red; color:black;")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    vp = pequeñoFormulario()
    vp.show()
    sys.exit(app.exec())
