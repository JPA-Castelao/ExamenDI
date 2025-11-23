import sys

from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QPushButton, QLabel, QApplication


class ventanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Ventanita")
        self.setGeometry(0, 0, 500, 1000)

        centralWidget = QWidget()
        self.setCentralWidget(centralWidget)

        self.layoutPrincipal = QVBoxLayout(centralWidget)

        "------------ELEMENTOS DE LA INTERFAZ---------------"

        self.btn_1 = QPushButton("Button 1")
        self.btn_2 = QPushButton("Button 2")
        self.etiqueta1 = QLabel("Etiqueta 1")

        self.layoutPrincipal.addWidget(self.etiqueta1)
        self.layoutPrincipal.addWidget(self.btn_1)
        self.layoutPrincipal.addWidget(self.btn_2)

        "-----------------------Funciones de botones--------------------"
        self.btn_1.clicked.connect(self.handle_1_click)
        self.btn_2.clicked.connect(self.handle_2_click)

    def handle_1_click(self):
        print("boton1 puslado")
        self.etiqueta1.setText("ddddddddddddddd")
        self.etiqueta1.setStyleSheet("background-color: red; color: white;")

    def handle_2_click(self):
        print("boton 2 puslado")
        self.etiqueta1.setText("asdasssssdasd")
        self.etiqueta1.setStyleSheet("color : green;")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    vp = ventanaPrincipal()
    vp.show()

    sys.exit(app.exec())
