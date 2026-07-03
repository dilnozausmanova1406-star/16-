import sys
from PyQt5.QtWidgets import *

class BMI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Калькулятор ИМТ")
        self.resize(350, 220)

        self.weightLabel = QLabel("Вес (кг):")
        self.weightEdit = QLineEdit()

        self.heightLabel = QLabel("Рост (см):")
        self.heightEdit = QLineEdit()

        self.button = QPushButton("Рассчитать")

        self.result = QLabel("")

        self.button.clicked.connect(self.calculate)

        layout = QVBoxLayout()

        layout.addWidget(self.weightLabel)
        layout.addWidget(self.weightEdit)
        layout.addWidget(self.heightLabel)
        layout.addWidget(self.heightEdit)
        layout.addWidget(self.button)
        layout.addWidget(self.result)

        self.setLayout(layout)

    def calculate(self):
        try:
            weight = float(self.weightEdit.text())
            height = float(self.heightEdit.text()) / 100

            bmi = weight / (height ** 2)

            if bmi < 18.5:
                status = "Недостаточный вес"
            elif bmi < 25:
                status = "Норма"
            elif bmi < 30:
                status = "Избыточный вес"
            else:
                status = "Ожирение"

            self.result.setText(
                f"ИМТ = {bmi:.2f}\nКатегория: {status}"
            )

        except:
            self.result.setText("Введите корректные данные!")

app = QApplication(sys.argv)

window = BMI()
window.show()

sys.exit(app.exec_())