import sys

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget


class GraphWindow(QWidget):
    def __init__(self, main_window):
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

        self.ax.grid(True, color="lightgray", alpha=0.3)
        self.mainLayout.addWidget(self.canvas)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GraphWindow(None)
    window.show()
    raise SystemExit(app.exec())
