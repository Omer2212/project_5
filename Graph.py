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
)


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
        self.ax.set_facecolor("#252433")
        self.ax.set_xlabel("Time (s)", color="white")
        self.ax.set_ylabel("Temperature (°C)", color="white")
        self.ax.tick_params(axis="both", colors="white")

        for spine in self.ax.spines.values():
            spine.set_color("white")

        self.line1, = self.ax.plot([], [], color="red", label="Body 1")
        self.line2, = self.ax.plot([], [], color="lightblue", label="Body 2")
        legend = self.ax.legend()
        legend.get_frame().set_facecolor("#252433")
        legend.get_frame().set_edgecolor("white")
        for text in legend.get_texts():
            text.set_color("white")

        self.mainLayout.addWidget(self.canvas)

        buttonLayout = QHBoxLayout()
        buttonLayout.setObjectName("buttonLayout")
        self.mainLayout.addLayout(buttonLayout)

        self.draw_button = QPushButton("Draw")
        self.draw_button.setObjectName("drawButton")
        self.draw_button.setEnabled(self.main_window is not None)
        self.draw_button.clicked.connect(self.draw_graphs)
        buttonLayout.addWidget(self.draw_button)

        self.clear_button = QPushButton("Clear")
        self.clear_button.setObjectName("clearButton")
        self.clear_button.clicked.connect(self.clear_graphs)
        buttonLayout.addWidget(self.clear_button)

        self.export_button = QPushButton("Export")
        self.export_button.setObjectName("export_button")
        self.export_button.setFixedSize(80, 30)
        buttonLayout.addWidget(self.export_button)

    def draw_graphs(self):
        self.line1.set_data(
            self.main_window.time_history, self.main_window.t1_history
        )
        self.line2.set_data(
            self.main_window.time_history, self.main_window.t2_history
        )
        self.ax.relim()
        self.ax.autoscale_view()
        self.canvas.draw_idle()

    def clear_graphs(self):
        self.line1.set_data([], [])
        self.line2.set_data([], [])
        self.ax.relim()
        self.ax.autoscale_view()
        self.canvas.draw_idle()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GraphWindow(None)
    window.show()
    raise SystemExit(app.exec())
