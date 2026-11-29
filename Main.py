import sys
from PySide6.QtCore import Qt, QTimer
from PySide6.QtCore import QTimer, Qt
from PySide6.QtWidgets import (
    QApplication,
    QAbstractSpinBox,
    QDoubleSpinBox,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)
from Body import Body
from About import AboutWindow
from Graph import GraphWindow

class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("heat_Transfer_Window")
        self.setWindowTitle("Heat Transfer")
        self.setMinimumSize(450, 350)
        self.setStyleSheet("#heat_Transfer_Window { background-color: #252433; }")

        self.counter = 0
        self.time_history = []
        self.t1_history = []
        self.t2_history = []

        self.b1 = Body(1, 1, 0)
        self.b2 = Body(1, 1, 0)
        self.dt = 0.01
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

        self.graph_window = GraphWindow(self)

        self.setupUI()

    def setupUI(self):
        self.mainLayout = QVBoxLayout(self)
        self.mainLayout.setObjectName("mainLayout")

        topLayout = QHBoxLayout()
        topLayout.setObjectName("topLayout")
        topLayout.setSpacing(0)
        self.mainLayout.addLayout(topLayout)

        self.slider1 = QSlider(Qt.Orientation.Vertical)
        self.slider1.setObjectName("slider1")
        self.slider1.setRange(0, 200)
        self.slider1.setValue(200)
        topLayout.addWidget(self.slider1)
        self.slider1.valueChanged.connect(self.left_temperature_changed)

        self.body1 = QLabel()
        self.body1.setObjectName("body1")
        self.body1.setFixedSize(70, 130)
        self.body1.setStyleSheet(
            "background-color: red; border: 1px solid black; border-radius: 8px;"
        )
        topLayout.addWidget(self.body1, alignment=Qt.AlignmentFlag.AlignBottom)

        middleLayout = QVBoxLayout()
        middleLayout.setObjectName("middleLayout")
        middleLayout.setContentsMargins(0, 0, 0, 0)
        topLayout.addLayout(middleLayout)

        conductivityLabel = QLabel("Conductivity")
        conductivityLabel.setObjectName("conductivityLabel")
        conductivityLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        conductivityLabel.setFixedHeight(conductivityLabel.sizeHint().height())

        self.conductivity = QDoubleSpinBox()
        self.conductivity.setObjectName("conductivity")
        self.conductivity.setRange(0.01, 100)
        self.conductivity.setDecimals(2)
        self.conductivity.setValue(1)
        self.conductivity.setSuffix(" J/s°C")
        self.conductivity.setFixedWidth(150)

        middleLayout.addStretch()
        self.connector_area = QWidget()
        self.connector_area.setObjectName("connectorArea")
        self.connector_area.setFixedHeight(self.body1.height())
        connectorLayout = QVBoxLayout(self.connector_area)
        connectorLayout.setContentsMargins(0, 0, 0, 0)
        connectorLayout.setSpacing(6)
        connectorLayout.addWidget(conductivityLabel)
        connectorLayout.addWidget(
            self.conductivity, alignment=Qt.AlignmentFlag.AlignHCenter
        )

        self.bar = QLabel()
        self.bar.setObjectName("bar")
        self.bar.setFixedHeight(20)
        self.bar.setStyleSheet("background-color: gray;")
        connectorLayout.addWidget(self.bar)
        connectorLayout.addStretch()
        middleLayout.addWidget(self.connector_area)

        self.body2 = QLabel()
        self.body2.setObjectName("body2")
        self.body2.setFixedSize(70, 130)
        self.body2.setStyleSheet(
            "background-color: black; border: 1px solid black; border-radius: 8px;"
        )
        topLayout.addWidget(self.body2, alignment=Qt.AlignmentFlag.AlignBottom)

        self.slider2 = QSlider(Qt.Orientation.Vertical)
        self.slider2.setObjectName("slider2")
        self.slider2.setRange(0, 200)
        self.slider2.setValue(0)
        topLayout.addWidget(self.slider2)
        self.slider2.valueChanged.connect(self.right_temperature_changed)

        infoLayout = QGridLayout()
        infoLayout.setObjectName("infoLayout")
        infoLayout.setColumnStretch(2, 1)
        self.mainLayout.addLayout(infoLayout)

        tempLabel1 = QLabel("Temp.")
        tempLabel1.setObjectName("tempLabel1")
        infoLayout.addWidget(tempLabel1, 0, 0)

        self.start_button = QPushButton("Start")
        self.start_button.setObjectName("start_button")
        self.start_button.setCheckable(True)
        self.start_button.setFixedSize(80, 30)
        self.start_button.setStyleSheet("color: green;")
        infoLayout.addWidget(
            self.start_button, 0, 2, Qt.AlignmentFlag.AlignCenter
        )
        self.start_button.toggled.connect(self.start_stop_button_method)

        self.temp1 = QDoubleSpinBox()
        self.temp1.setObjectName("temp1")
        self.temp1.setReadOnly(True)
        self.temp1.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        self.temp1.setStyleSheet("background-color: lightgray; color: black;")
        self.temp1.setDecimals(1)
        self.temp1.setRange(0, 200)
        self.temp1.setValue(200)
        self.temp1.setSuffix(" °C")
        infoLayout.addWidget(self.temp1, 0, 1)

        self.temp2 = QDoubleSpinBox()
        self.temp2.setObjectName("temp2")
        self.temp2.setReadOnly(True)
        self.temp2.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        self.temp2.setStyleSheet("background-color: lightgray; color: black;")
        self.temp2.setDecimals(1)
        self.temp2.setRange(0, 200)
        self.temp2.setValue(0)
        self.temp2.setSuffix(" °C")
        infoLayout.addWidget(self.temp2, 0, 3)

        tempLabel2 = QLabel("Temp.")
        tempLabel2.setObjectName("tempLabel2")
        infoLayout.addWidget(tempLabel2, 0, 4)

        massLabel1 = QLabel("Mass")
        massLabel1.setObjectName("massLabel1")
        infoLayout.addWidget(massLabel1, 1, 0)

        self.graphs_button = QPushButton("Graphs")
        self.graphs_button.setObjectName("graphs_button")
        self.graphs_button.setFixedSize(80, 30)
        infoLayout.addWidget(
            self.graphs_button, 1, 2, Qt.AlignmentFlag.AlignCenter
        )
        self.graphs_button.clicked.connect(self.open_graphs)

        self.mass1 = QDoubleSpinBox()
        self.mass1.setObjectName("mass1")
        self.mass1.setRange(0.01, 10000)
        self.mass1.setDecimals(2)
        self.mass1.setValue(10)
        self.mass1.setSuffix(" kg")
        infoLayout.addWidget(self.mass1, 1, 1)

        self.mass2 = QDoubleSpinBox()
        self.mass2.setObjectName("mass2")
        self.mass2.setRange(0.01, 10000)
        self.mass2.setDecimals(2)
        self.mass2.setValue(10)
        self.mass2.setSuffix(" kg")
        infoLayout.addWidget(self.mass2, 1, 3)

        massLabel2 = QLabel("Mass")
        massLabel2.setObjectName("massLabel2")
        infoLayout.addWidget(massLabel2, 1, 4)

        capLabel1 = QLabel("H. Cap.")
        capLabel1.setObjectName("capLabel1")
        infoLayout.addWidget(capLabel1, 2, 0)

        self.about_button = QPushButton("About")
        self.about_button.setObjectName("about_button")
        self.about_button.setFixedSize(80, 30)
        infoLayout.addWidget(
            self.about_button, 2, 2, Qt.AlignmentFlag.AlignCenter)
        self.about_button.clicked.connect(self.open_about)


        self.cap1 = QDoubleSpinBox()
        self.cap1.setObjectName("cap1")
        self.cap1.setRange(0.01, 10000)
        self.cap1.setDecimals(2)
        self.cap1.setValue(0.4)
        self.cap1.setSuffix(" J/kg°C")
        infoLayout.addWidget(self.cap1, 2, 1)

        self.cap2 = QDoubleSpinBox()
        self.cap2.setObjectName("cap2")
        self.cap2.setRange(0.01, 10000)
        self.cap2.setDecimals(2)
        self.cap2.setValue(0.4)
        self.cap2.setSuffix(" J/kg°C")
        infoLayout.addWidget(self.cap2, 2, 3)

        capLabel2 = QLabel("H. Cap.")
        capLabel2.setObjectName("capLabel2")
        infoLayout.addWidget(capLabel2, 2, 4)

        self.export_button = QPushButton("Export")
        self.export_button.setObjectName("export_button")
        self.export_button.setFixedSize(80, 30)
        infoLayout.addWidget(
            self.export_button, 3, 2, Qt.AlignmentFlag.AlignCenter
        )

    def open_graphs(self):
        self.graph_window.show()

    def closeEvent(self, event):
        self.graph_window.close()

    def open_about(self):
        self.about_window = AboutWindow()
        self.about_window.show()

    def left_temperature_changed(self):
        value = self.slider1.value()
        self.temp1.setValue(value)
        red = int(value * 255 / 200)
        self.body1.setStyleSheet(
            f"background-color: rgb({red}, 0, 0); border: 1px solid black; border-radius: 8px;")

    def left_temperature_changed(self):
        value = self.slider1.value()
        self.temp1.setValue(value)
        red = int(value * 255 / 200)
        self.body1.setStyleSheet(f"background-color: rgb({red}, 0, 0); border: 1px solid black; border-radius: 8px;")

    def right_temperature_changed(self):
        value = self.slider2.value()
        self.temp2.setValue(value)
        red = int(value * 255 / 200)
        self.body2.setStyleSheet(f"background-color: rgb({red}, 0, 0); border: 1px solid black; border-radius: 8px;")

    def start_stop_button_method(self):
        if self.start_button.isChecked():
            self.b1 = Body(self.mass1.value(), self.cap1.value(), self.temp1.value())
            self.b2 = Body(self.mass2.value(), self.cap2.value(), self.temp2.value())

            self.counter = 0
            self.time_history = []
            self.t1_history = []
            self.t2_history = []

            self.start_button.setText("Stop")
            self.timer.start(10)
        else:
            self.timer.stop()
            self.start_button.setText("Start")

    def timer_method(self):
        sigma = self.conductivity.value()
        T1 = self.b1.temperature
        T2 = self.b2.temperature

        I1 = sigma * (T2 - T1)
        I2 = sigma * (T1 - T2)

        Q1 = I1 * self.dt
        Q2 = I2 * self.dt

        T1 = self.b1.add_heat(Q1)
        T2 = self.b2.add_heat(Q2)

        self.slider1.setValue(round(T1))
        self.slider2.setValue(round(T2))
        self.temp1.setValue(T1)
        self.temp2.setValue(T2)

        self.counter += 1
        self.time_history.append(self.counter * self.dt)
        self.t1_history.append(T1)
        self.t2_history.append(T2)

def main():
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
