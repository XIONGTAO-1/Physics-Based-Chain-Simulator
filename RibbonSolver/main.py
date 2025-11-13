#!/usr/bin/env -S uv run --script

import sys
from PySide6.QtWidgets import QApplication

from ui.main_window import MainWindow

import config

if __name__ == "__main__":
    app = QApplication(sys.argv)

    main_window = MainWindow()
    main_window.setWindowTitle("Python 2D Ribbon Solver")
    main_window.resize(config.DEFAULT_WINDOW_WIDTH, config.DEFAULT_WINDOW_HEIGHT)

    main_window.show()

    sys.exit(app.exec_())