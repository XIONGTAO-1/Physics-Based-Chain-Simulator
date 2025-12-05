from PySide6.QtWidgets import QMainWindow
import RibbonSolver.config as config
from RibbonSolver.ui.opengl_widget import OpenGLWidget


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Python 2D Ribbon Solver")
        self.resize(config.DEFAULT_WINDOW_WIDTH, config.DEFAULT_WINDOW_HEIGHT)
        
        # Create OpenGL widget for rendering
        self.opengl_widget = OpenGLWidget(self)
        self.setCentralWidget(self.opengl_widget)

