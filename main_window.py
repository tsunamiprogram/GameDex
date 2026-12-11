from PySide6.QtWidgets import QMainWindow
from utils import cargar_ui


class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        cargar_ui("main_window.ui", self)
        self.setWindowTitle("GameDex - Biblioteca Personal")
        self.resize(950, 650)