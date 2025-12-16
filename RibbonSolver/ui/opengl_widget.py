"""
OpenGL widget for ribbon rendering.
Uses VAOFactory pattern.

"""

from PySide6.QtOpenGLWidgets import QOpenGLWidget
from PySide6.QtCore import QTimer
from PySide6.QtGui import QMouseEvent
from OpenGL import GL
from ncca.ngl import Vec2, ShaderLib, VAOFactory, VAOType, Mat4, VertexData
import numpy as np
import os

from RibbonSolver.core.ribbon_solver import RibbonSolver
import RibbonSolver.config as config


class OpenGLWidget(QOpenGLWidget):
    """
    OpenGL rendering widget for visualizing the ribbon solver.
    Uses modern Core Profile OpenGL with VAOFactory pattern.
    """

    def __init__(self, parent=None):
        """Initialize the widget with solver and mouse tracking."""
        # Note: OpenGL Core Profile is set in main.py before QApplication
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
        
        # VAOs will be created in initializeGL
        self.line_vao = None
        self.point_vao = None
        self.shader_initialized = False
        
        # Setup update timer for animation
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_simulation)
        self.timer.start(config.UPDATE_TIMER_MS)

    def initializeGL(self):
        """
        Initialize OpenGL context, shaders, and VAOs.
        Called once when the widget is first shown.
        """
        # Set the clear color (background)
        GL.glClearColor(0.1, 0.1, 0.15, 1.0)
        
        # Enable blending for smooth lines
        GL.glEnable(GL.GL_BLEND)
        GL.glBlendFunc(GL.GL_SRC_ALPHA, GL.GL_ONE_MINUS_SRC_ALPHA)
        
        # Load custom ribbon shader from project shaders folder
        shader_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "shaders")
        vert_path = os.path.join(shader_dir, "Vertex.glsl")
        frag_path = os.path.join(shader_dir, "Fragment.glsl")
        
        ShaderLib.load_shader("RibbonShader", vert_path, frag_path)
        
        # Create VAOs using VAOFactory (NCCA Lab pattern)
        # VAOType.SIMPLE creates a single-buffer VAO
        self.line_vao = VAOFactory.create_vao(VAOType.SIMPLE, GL.GL_LINE_STRIP)
        self.point_vao = VAOFactory.create_vao(VAOType.SIMPLE, GL.GL_POINTS)
        
        # Initialize with empty data using context manager
        with self.line_vao as vao:
            data = VertexData(data=np.array([], dtype=np.float32), size=0)
            vao.set_data(data)
        
        with self.point_vao as vao:
            data = VertexData(data=np.array([], dtype=np.float32), size=0)
            vao.set_data(data)
        
        self.shader_initialized = True

    def resizeGL(self, width: int, height: int):
        """
        Handle widget resize events.
        Updates the OpenGL viewport.
        """
        GL.glViewport(0, 0, width, height)

    def paintGL(self):
        """
        Render the ribbon visualization using modern OpenGL.
        Uses VAOFactory pattern with context manager.
        """
        # Clear the screen
        GL.glClear(GL.GL_COLOR_BUFFER_BIT | GL.GL_DEPTH_BUFFER_BIT)
        
        if not self.shader_initialized:
            return
        
        # Get current ribbon points from solver
        points = self.solver.get_points()
        
        if len(points) < 2:
            return
        
        # Convert Vec2 list to numpy float32 array
        # Format: [x1, y1, z1, x2, y2, z2, ...] (z=0 for 2D)
        vertex_array = np.array(
            [[p.x, p.y, 0.0] for p in points],
            dtype=np.float32
        ).flatten()
        
        # Use the ribbon shader
        ShaderLib.use("RibbonShader")
        
        # Set MVP matrix (identity for 2D, coordinates already in [-1,1])
        mvp = Mat4()  # Identity matrix
        ShaderLib.set_uniform("MVP", mvp)
        
        # Draw the ribbon as connected line segments (cyan color)
        ShaderLib.set_uniform("Colour", 0.3, 0.8, 1.0, 1.0)
        
        # Draw lines using context manager pattern (NCCA Lab standard)
        with self.line_vao as vao:
            # Create VertexData with the vertex array
            data = VertexData(data=vertex_array, size=3, mode=GL.GL_DYNAMIC_DRAW)
            vao.set_data(data)
            # Set vertex attribute pointer: location 0, 3 floats per vertex
            vao.set_vertex_attribute_pointer(0, 3, GL.GL_FLOAT, 0, 0)
            vao.set_num_indices(len(points))
            vao.draw()
        
        # Draw points with orange color
        ShaderLib.set_uniform("Colour", 1.0, 0.5, 0.2, 1.0)
        
        with self.point_vao as vao:
            # Create VertexData with the vertex array
            data = VertexData(data=vertex_array, size=3, mode=GL.GL_DYNAMIC_DRAW)
            vao.set_data(data)
            # Set vertex attribute pointer: location 0, 3 floats per vertex
            vao.set_vertex_attribute_pointer(0, 3, GL.GL_FLOAT, 0, 0)
            vao.set_num_indices(len(points))
            vao.draw()
        
        # Deactivate shader
        ShaderLib.use(None)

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
        x = (float(event.position().x()) / width) * 2.0 - 1.0
        y = 1.0 - (float(event.position().y()) / height) * 2.0
        
        # Update mouse position (no aspect ratio correction since MVP is identity)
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
