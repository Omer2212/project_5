import os
import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget


class AboutWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("aboutWindow")
        self.setWindowTitle("About")
        self.setFixedSize(400, 500)
        self.setStyleSheet("#aboutWindow { background-color: #252433; }")
        self.setupUI()

    def setupUI(self):
        self.mainLayout = QVBoxLayout(self)
        self.mainLayout.setObjectName("mainLayout")
        self.mainLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.title_label = QLabel("Heat Transfer Simulator")
        self.title_label.setObjectName("titleLabel")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setStyleSheet(
            "font-size: 20pt; font-weight: bold; color: white;"
        )
        self.mainLayout.addWidget(
            self.title_label, alignment=Qt.AlignmentFlag.AlignCenter
        )

        self.image_label = QLabel()
        self.image_label.setObjectName("imageLabel")
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        image_path = os.path.join(os.path.dirname(__file__), "about.png")
        pixmap = QPixmap(image_path)
        self.image_label.setPixmap(
            pixmap.scaled(
                200,
                200,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )
        self.mainLayout.addWidget(
            self.image_label, alignment=Qt.AlignmentFlag.AlignCenter
        )

        self.description_label = QLabel(
            "A simulation of heat transfer between two bodies. "
            "Set the mass, heat capacity and conductivity, move the sliders "
            "to choose the temperatures and press Start."
        )
        self.description_label.setObjectName("descriptionLabel")
        self.description_label.setWordWrap(True)
        self.description_label.setFixedWidth(360)
        self.description_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.description_label.setStyleSheet("color: white;")
        self.mainLayout.addWidget(
            self.description_label, alignment=Qt.AlignmentFlag.AlignCenter
        )

        self.credits_label = QLabel(
            "Created by: OMER BAR\nMechatronics course, 2026"
        )
        self.credits_label.setObjectName("creditsLabel")
        self.credits_label.setTextFormat(Qt.TextFormat.PlainText)
        self.credits_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.credits_label.setStyleSheet("color: lightgray;")
        self.mainLayout.addWidget(
            self.credits_label, alignment=Qt.AlignmentFlag.AlignCenter
        )

        self.link_label = QLabel(
            '<a href="https://github.com/Omer2212/project_5">'
            "View project on GitHub</a>"
        )
        self.link_label.setObjectName("linkLabel")
        self.link_label.setOpenExternalLinks(True)
        self.link_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.link_label.setStyleSheet("color: #87CEFA;")
        self.mainLayout.addWidget(
            self.link_label, alignment=Qt.AlignmentFlag.AlignCenter
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AboutWindow()
    window.show()
    raise SystemExit(app.exec())
