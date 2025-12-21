"""
Controls Widget - UI panel for physics settings.
Loads layout from .ui file and sends signals when values change.
"""

import os
from PySide6.QtWidgets import QWidget, QVBoxLayout
from PySide6.QtCore import Signal, QFile
from PySide6.QtUiTools import QUiLoader


class ControlsWidget(QWidget):
    """Widget for physics controls. Loads UI from file."""

    stiffness_changed = Signal(float)
    damping_changed = Signal(float)
    gravity_changed = Signal(float)
    point_count_changed = Signal(int)
    point_size_changed = Signal(float)

    def __init__(self, parent=None):
        super().__init__(parent)
        
        self.load_ui("controls_widget.ui")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.ui)

        self._connect_signals()

    def load_ui(self, ui_file_name: str) -> None:
        """Load UI from .ui file."""
        loader = QUiLoader()
        ui_file = QFile(os.path.join(os.path.dirname(__file__), ui_file_name))
        ui_file.open(QFile.ReadOnly)
        self.ui = loader.load(ui_file, self)
        ui_file.close()

    def _connect_signals(self):
        """Link UI controls to signal handlers."""
        self.ui.stiffness_spinbox.valueChanged.connect(self._on_stiffness_changed)
        self.ui.damping_spinbox.valueChanged.connect(self._on_damping_changed)
        self.ui.gravity_spinbox.valueChanged.connect(self._on_gravity_changed)
        self.ui.count_spin.valueChanged.connect(self._on_count_changed)
        self.ui.pointsize_spinbox.valueChanged.connect(self._on_pointsize_changed)

    def _on_stiffness_changed(self, value: float):
        """Stiffness 1.0-3.0: lower = stiffer, higher = more stretchy."""
        self.stiffness_changed.emit(value)

    def _on_damping_changed(self, value: float):
        """Damping 0-1: lower = stops faster, higher = bounces longer."""
        self.damping_changed.emit(value)

    def _on_gravity_changed(self, value: float):
        """Spinbox -1 to 1, emit -0.1 to 0.1 (scaled by /10)."""
        gravity = value / 10.0
        self.gravity_changed.emit(gravity)

    def _on_count_changed(self, value: int):
        """Send new point count."""
        self.point_count_changed.emit(value)

    def _on_pointsize_changed(self, value: float):
        """Send new point size."""
        self.point_size_changed.emit(value)
