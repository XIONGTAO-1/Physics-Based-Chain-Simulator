from PySide6.QtWidgets import QMainWindow, QLabel
import RibbonSolver.config as config

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Python 2D Ribbon Solver")
        self.resize(config.DEFAULT_WINDOW_WIDTH, config.DEFAULT_WINDOW_HEIGHT)
        
        # Placeholder central widget
        label = QLabel("Ribbon Solver Placeholder")
        self.setCentralWidget(label)
