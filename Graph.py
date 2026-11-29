import sys

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
    QComboBox,
)
import os

class GraphWindow(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setObjectName("graphWindow")
        self.setWindowTitle("Graphs")
        self.setMinimumSize(600, 450)
        self.setStyleSheet("#graphWindow { background-color: #252433; }")
        self.setupUI()

    def setupUI(self):
        self.mainLayout = QVBoxLayout(self)
        self.mainLayout.setObjectName("mainLayout")

        self.title_label = QLabel("Temperature over Time")
        self.title_label.setObjectName("titleLabel")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setStyleSheet(
            "font-size: 16pt; font-weight: bold; color: white;"
        )
        self.mainLayout.addWidget(self.title_label)

        self.figure = Figure(facecolor="#252433")
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setObjectName("figureCanvas")
        self.ax = self.figure.add_subplot(111)
        self.style_graph()

        self.mainLayout.addWidget(self.canvas)

        buttonLayout = QHBoxLayout()
        buttonLayout.setObjectName("buttonLayout")
        self.mainLayout.addLayout(buttonLayout)

        self.body_label = QLabel("Body:")
        self.body_label.setStyleSheet("color: white;")
        buttonLayout.addWidget(self.body_label)

        self.body_select = QComboBox()
        self.body_select.setObjectName("bodySelect")
        self.body_select.addItems(["Body 1", "Body 2", "Both"])
        buttonLayout.addWidget(self.body_select)

        self.plot_button = QPushButton("Plot")
        self.plot_button.setObjectName("plotButton")
        buttonLayout.addWidget(self.plot_button)

        self.clear_button = QPushButton("Clear")
        self.clear_button.setObjectName("clearButton")
        buttonLayout.addWidget(self.clear_button)

        self.export_button = QPushButton("Export")
        self.export_button.setObjectName("export_button")
        self.export_button.setFixedSize(80, 30)
        buttonLayout.addWidget(self.export_button)

        self.plot_button.clicked.connect(self.plot_graph)
        self.clear_button.clicked.connect(self.clear_graph)
        self.export_button.clicked.connect(self.export_csv)

    def plot_graph(self):
        choice = self.body_select.currentText()

        if choice == "Body 1":
            self.ax.plot(self.main_window.time_history, self.main_window.t1_history, color="red", label="Body 1")
        elif choice == "Body 2":
            self.ax.plot(self.main_window.time_history, self.main_window.t2_history, color="lightblue", label="Body 2")
        else:
            self.ax.plot(self.main_window.time_history, self.main_window.t1_history, color="red", label="Body 1")
            self.ax.plot(self.main_window.time_history, self.main_window.t2_history, color="lightblue", label="Body 2")

        self.ax.legend()
        self.canvas.draw()

    def clear_graph(self):
        self.ax.clear()
        self.style_graph()
        self.canvas.draw()

    def export_csv(self):
        file = open("heat_transfer_data.csv", "w")
        file.write("Time (s),Temperature 1 (C),Temperature 2 (C)\n")

        for i in range(len(self.main_window.time_history)):
            time = self.main_window.time_history[i]
            t1 = self.main_window.t1_history[i]
            t2 = self.main_window.t2_history[i]
            file.write(f"{time},{t1},{t2}\n")

        file.close()
        os.startfile("heat_transfer_data.csv")

    def style_graph(self):
        self.ax.set_facecolor("#252433")
        self.ax.set_xlabel("Time (s)", color="white")
        self.ax.set_ylabel("Temperature (°C)", color="white")
        self.ax.tick_params(axis="both", colors="white")

        for spine in self.ax.spines.values():
            spine.set_color("white")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GraphWindow(None)
    window.show()
    raise SystemExit(app.exec())
