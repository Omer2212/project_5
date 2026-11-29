import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QDoubleSpinBox,
    QHBoxLayout,
    QLabel,
    QSlider,
    QVBoxLayout,
    QWidget,
)


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("heat_Transfer_Window")
        self.setWindowTitle("Heat Transfer")
        self.setMinimumSize(500, 350)
        self.setStyleSheet("#heat_Transfer_Window { background-color: #252433; }")


        self.setupUI()

    def setupUI(self):
        self.mainLayout = QVBoxLayout(self)
        self.mainLayout.setObjectName("mainLayout")

        topLayout = QHBoxLayout()
        topLayout.setObjectName("topLayout")
        self.mainLayout.addLayout(topLayout)

        self.slider1 = QSlider(Qt.Orientation.Vertical)
        self.slider1.setObjectName("slider1")
        self.slider1.setRange(0, 1000)
        self.slider1.setValue(200)
        topLayout.addWidget(self.slider1)

        self.body1 = QLabel()
        self.body1.setObjectName("body1")
        self.body1.setFixedSize(70, 80)
        self.body1.setStyleSheet(
            "background-color: red; border: 1px solid black; border-radius: 8px;"
        )
        topLayout.addWidget(self.body1)

        middleLayout = QVBoxLayout()
        middleLayout.setObjectName("middleLayout")
        topLayout.addLayout(middleLayout)

        conductivityLabel = QLabel("Conductivity")
        conductivityLabel.setObjectName("conductivityLabel")
        conductivityLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        middleLayout.addWidget(conductivityLabel)

        self.conductivity = QDoubleSpinBox()
        self.conductivity.setObjectName("conductivity")
        self.conductivity.setRange(0.01, 100)
        self.conductivity.setDecimals(2)
        self.conductivity.setValue(1)
        self.conductivity.setSuffix(" J/s°C")
        middleLayout.addWidget(self.conductivity)

        self.bar = QLabel()
        self.bar.setObjectName("bar")
        self.bar.setFixedHeight(20)
        self.bar.setStyleSheet("background-color: gray;")
        middleLayout.addWidget(self.bar)

        self.body2 = QLabel()
        self.body2.setObjectName("body2")
        self.body2.setFixedSize(70, 80)
        self.body2.setStyleSheet(
            "background-color: black; border: 1px solid black; border-radius: 8px;"
        )
        topLayout.addWidget(self.body2)

        self.slider2 = QSlider(Qt.Orientation.Vertical)
        self.slider2.setObjectName("slider2")
        self.slider2.setRange(0, 1000)
        self.slider2.setValue(0)
        topLayout.addWidget(self.slider2)

def main():
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
