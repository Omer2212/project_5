import sys

from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("heat_Transfer_Window")
        self.setWindowTitle("Heat Transfer")
        self.setMinimumSize(500, 350)


        self.setupUI()

    def setupUI(self):
        self.mainLayout = QVBoxLayout(self)
        self.mainLayout.setObjectName("mainLayout")


def main():
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
