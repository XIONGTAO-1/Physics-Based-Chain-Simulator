"""Main Window - combines OpenGL view with control panel."""

from PySide6.QtWidgets import QMainWindow, QDockWidget
from PySide6.QtCore import Qt
import RibbonSolver.config as config
from RibbonSolver.ui.opengl_widget import OpenGLWidget
from RibbonSolver.ui.controls_widget import ControlsWidget


class MainWindow(QMainWindow):
    """Main app window with rendering area and controls dock."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Python 2D Ribbon Solver")
        self.resize(config.DEFAULT_WINDOW_WIDTH, config.DEFAULT_WINDOW_HEIGHT)

        # OpenGL widget in center
        self.opengl_widget = OpenGLWidget(self)
        self.setCentralWidget(self.opengl_widget)

        # Controls panel on the right (fixed, not movable)
        self.controls = ControlsWidget(self)
        self.dock = QDockWidget("Controls", self)
        self.dock.setWidget(self.controls)
        self.dock.setFeatures(QDockWidget.NoDockWidgetFeatures)
        self.addDockWidget(Qt.RightDockWidgetArea, self.dock)

        # Connect control signals to OpenGL widget
        self.controls.stiffness_changed.connect(self.opengl_widget.set_stiffness)
        self.controls.damping_changed.connect(self.opengl_widget.set_damping)
        self.controls.gravity_changed.connect(self.opengl_widget.set_gravity)
        self.controls.point_count_changed.connect(self.opengl_widget.set_point_count)
        self.controls.point_size_changed.connect(self.opengl_widget.set_point_size)
