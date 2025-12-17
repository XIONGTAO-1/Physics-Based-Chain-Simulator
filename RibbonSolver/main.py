#!/usr/bin/env -S uv run --script

"""
Entry point for Ribbon Solver application.
Sets up OpenGL and creates the main window.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QSurfaceFormat

from ui.main_window import MainWindow
import config


if __name__ == "__main__":
    # IMPORTANT: Set OpenGL Core Profile BEFORE creating QApplication
    fmt = QSurfaceFormat()
    fmt.setVersion(4, 1)
    fmt.setProfile(QSurfaceFormat.OpenGLContextProfile.CoreProfile)
    fmt.setDepthBufferSize(24)
    QSurfaceFormat.setDefaultFormat(fmt)
    print("OpenGL Core Profile 4.1 requested")
    
    app = QApplication(sys.argv)

    main_window = MainWindow()
    main_window.setWindowTitle("Python 2D Ribbon Solver")
    main_window.resize(config.DEFAULT_WINDOW_WIDTH, config.DEFAULT_WINDOW_HEIGHT)

    main_window.show()

    sys.exit(app.exec())