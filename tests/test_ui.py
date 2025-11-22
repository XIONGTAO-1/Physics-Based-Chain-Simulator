import pytest
from PySide6.QtWidgets import QApplication
from RibbonSolver.ui.main_window import MainWindow
import RibbonSolver.config as config

# Fixture to create the QApplication if it doesn't exist
@pytest.fixture(scope="session")
def qapp():
    app = QApplication.instance()
    if app is None:
        app = QApplication([])
    return app

def test_mainwindow_initialization(qapp, qtbot):
    """Test that MainWindow initializes correctly."""
    window = MainWindow()
    qtbot.addWidget(window)
    
    assert window.windowTitle() == "Python 2D Ribbon Solver"
    # Check if resize was called (size might not be exact due to OS decorations, but we can check it's not 0)
    assert window.width() > 0
    assert window.height() > 0
