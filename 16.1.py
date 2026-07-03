import sys
from PyQt5.QtWidgets import *

class Converter(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Конвертер температуры")
        self.resize(300, 180)

        self.label = QLabel("Введите температуру (°C):")

        self.input = QLineEdit()

        self.button = QPushButton("Перевести")

        self.result = QLabel("")

        self.button.clicked.connect(self.convert)

        layout = QVBoxLayout()

        layout.addWidget(self.label)
        layout.addWidget(self.input)
        layout.addWidget(self.button)
        layout.addWidget(self.result)

        self.setLayout(layout)

    def convert(self):
        try:
            c = float(self.input.text())

            f = c * 9 / 5 + 32
            k = c + 273.15

            self.result.setText(
                f"Фаренгейт: {f:.2f} °F\nКельвин: {k:.2f} K"
            )

        except:
            self.result.setText("Введите число!")

app = QApplication(sys.argv)

window = Converter()
window.show()

sys.exit(app.exec_())