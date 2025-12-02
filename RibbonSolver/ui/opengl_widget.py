from PySide6.QtOpenGLWidgets import QOpenGLWidget
from PySide6.QtCore import QTimer
from PySide6.QtGui import QMouseEvent
from OpenGL import GL
from ncca.ngl import Vec2

from RibbonSolver.core.ribbon_solver import RibbonSolver
import RibbonSolver.config as config


class OpenGLWidget(QOpenGLWidget):
    """
    OpenGL rendering widget for visualizing the ribbon solver.
    Handles OpenGL rendering, mouse interaction, and animation updates.
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Initialize the ribbon solver with default configuration
        self.solver = RibbonSolver(
            point_count=config.DEFAULT_POINT_COUNT,
            lerp_factor=config.DEFAULT_LERP_FACTOR,
            initial_pos=Vec2(0.0, 0.0)
        )
        
        # Mouse tracking for interactive control
        self.setMouseTracking(True)
        self.mouse_pos = Vec2(0.0, 0.0)
        
        # Setup update timer for animation
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_simulation)
        self.timer.start(config.UPDATE_TIMER_MS)

    def initializeGL(self):
        """
        Initialize OpenGL context and settings.
        Called once when the widget is first shown.
        """
        # Set the clear color (background)
        GL.glClearColor(0.1, 0.1, 0.15, 1.0)
        
        # Enable line smoothing for better visual quality
        GL.glEnable(GL.GL_LINE_SMOOTH)
        GL.glHint(GL.GL_LINE_SMOOTH_HINT, GL.GL_NICEST)
        
        # Enable blending for smooth lines
        GL.glEnable(GL.GL_BLEND)
        GL.glBlendFunc(GL.GL_SRC_ALPHA, GL.GL_ONE_MINUS_SRC_ALPHA)
        
        # Set line width
        GL.glLineWidth(2.0)

    def resizeGL(self, width: int, height: int):
        """
        Handle widget resize events.
        Updates the OpenGL viewport and projection.
        """
        GL.glViewport(0, 0, width, height)
        
        # Setup orthographic projection
        GL.glMatrixMode(GL.GL_PROJECTION)
        GL.glLoadIdentity()
        
        # Map coordinates to [-1, 1] range with aspect ratio correction
        aspect = width / height if height > 0 else 1.0
        GL.glOrtho(-aspect, aspect, -1.0, 1.0, -1.0, 1.0)
        
        GL.glMatrixMode(GL.GL_MODELVIEW)
        GL.glLoadIdentity()

    def paintGL(self):
        """
        Render the ribbon visualization.
        Called automatically by Qt whenever the widget needs to be redrawn.
        """
        # Clear the screen
        GL.glClear(GL.GL_COLOR_BUFFER_BIT | GL.GL_DEPTH_BUFFER_BIT)
        
        # Get current ribbon points from solver
        points = self.solver.get_points()
        
        if len(points) < 2:
            return
        
        # Draw the ribbon as connected line segments
        GL.glBegin(GL.GL_LINE_STRIP)
        GL.glColor3f(0.3, 0.8, 1.0)  # Cyan color
        
        for point in points:
            GL.glVertex2f(point.x, point.y)
        
        GL.glEnd()
        
        # Draw points to visualize each node
        GL.glPointSize(6.0)
        GL.glBegin(GL.GL_POINTS)
        
        for i, point in enumerate(points):
            # Color gradient from head (bright) to tail (dim)
            intensity = 1.0 - (i / len(points)) * 0.7
            GL.glColor3f(1.0 * intensity, 0.5 * intensity, 0.2 * intensity)
            GL.glVertex2f(point.x, point.y)
        
        GL.glEnd()

    def mouseMoveEvent(self, event: QMouseEvent):
        """
        Handle mouse movement to drive the ribbon's head position.
        Converts window coordinates to normalized OpenGL coordinates.
        """
        # Get widget dimensions
        width = self.width()
        height = self.height()
        
        if width == 0 or height == 0:
            return
        
        # Convert mouse position from window coordinates to normalized [-1, 1] range
        # Qt coordinates: (0,0) is top-left, (width, height) is bottom-right
        # OpenGL coordinates: (-1, 1) is top-left, (1, -1) is bottom-right
        x = (float(event.position().x()) / width) * 2.0 - 1.0
        y = 1.0 - (float(event.position().y()) / height) * 2.0
        
        # Apply aspect ratio correction
        aspect = width / height
        x *= aspect
        
        # Update mouse position
        self.mouse_pos = Vec2(x, y)

    def update_simulation(self):
        """
        Update the solver with the current mouse position.
        Called by the timer at regular intervals.
        """
        # Update solver with current mouse position (driver)
        self.solver.update(self.mouse_pos)
        
        # Trigger a repaint
        self.update()

    def set_lerp_factor(self, factor: float):
        """
        Update the lerp factor (controls smoothness/stiffness).
        Can be called from UI controls like sliders.
        """
        self.solver.set_lerp_factor(factor)

    def set_point_count(self, count: int):
        """
        Update the number of points in the ribbon.
        Can be called from UI controls like spinboxes.
        """
        self.solver.set_point_count(count)
