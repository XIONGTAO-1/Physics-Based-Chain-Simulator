"""OpenGL widget for ribbon rendering."""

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
    """Widget that draws the ribbon animation."""

    def __init__(self, parent=None):
        """Initialize the widget with solver and mouse tracking."""
        super().__init__(parent)
        
        # Initialize the ribbon solver with default configuration
        self.solver = RibbonSolver(
            point_count=config.DEFAULT_POINT_COUNT,
            initial_pos=Vec2(0.0, 0.0)
        )
        
        # Mouse tracking for interactive control
        self.setMouseTracking(True)
        self.mouse_pos = Vec2(0.0, 0.0)
        
        # VAOs will be created in initializeGL
        self.line_vao = None
        self.point_vao = None
        self.shader_initialized = False
        self.point_size = 8.0  # default point size
        
        # Setup update timer for animation
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_simulation)
        self.timer.start(config.UPDATE_TIMER_MS)

    def initializeGL(self):
        """Initialize OpenGL context, shaders, and VAOs."""
        # Set the clear color (background)
        GL.glClearColor(0.1, 0.1, 0.15, 1.0)
        
        # Enable blending for smooth lines
        GL.glEnable(GL.GL_BLEND)
        GL.glBlendFunc(GL.GL_SRC_ALPHA, GL.GL_ONE_MINUS_SRC_ALPHA)
        
        # Enable shader-controlled point size
        GL.glEnable(GL.GL_PROGRAM_POINT_SIZE)
        
        # Load custom ribbon shader from project shaders folder
        shader_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "shaders")
        vert_path = os.path.join(shader_dir, "Vertex.glsl")
        frag_path = os.path.join(shader_dir, "Fragment.glsl")
        ShaderLib.load_shader("RibbonShader", vert_path, frag_path)
        
        # Create VAOs using VAOFactory
        self.line_vao = VAOFactory.create_vao(VAOType.SIMPLE, GL.GL_LINE_STRIP)
        self.point_vao = VAOFactory.create_vao(VAOType.SIMPLE, GL.GL_POINTS)
        
        # Initialize with empty data
        with self.line_vao as vao:
            data = VertexData(data=np.array([], dtype=np.float32), size=0)
            vao.set_data(data)
        
        with self.point_vao as vao:
            data = VertexData(data=np.array([], dtype=np.float32), size=0)
            vao.set_data(data)
        
        self.shader_initialized = True

    def resizeGL(self, width: int, height: int):
        """Handle widget resize events."""
        GL.glViewport(0, 0, width, height)

    def paintGL(self):
        """Render the ribbon visualization."""
        GL.glClear(GL.GL_COLOR_BUFFER_BIT | GL.GL_DEPTH_BUFFER_BIT)
        
        if not self.shader_initialized:
            return
        
        # Get current ribbon points from solver
        points = self.solver.points
        
        if len(points) < 2:
            return
        
        # Convert Vec2 list to numpy float32 array
        vertex_array = np.array(
            [[p.x, p.y, 0.0] for p in points],
            dtype=np.float32
        ).flatten()
        
        # Use the ribbon shader
        ShaderLib.use("RibbonShader")
        
        # Set MVP matrix (identity for 2D)
        mvp = Mat4()
        ShaderLib.set_uniform("MVP", mvp)
        
        # Create vertex data once, reuse for both draws
        vertex_data = VertexData(data=vertex_array, size=3, mode=GL.GL_DYNAMIC_DRAW)
        num_points = len(points)
        
        # Draw lines (cyan color)
        ShaderLib.set_uniform("Colour", 0.3, 0.8, 1.0, 1.0)
        with self.line_vao as vao:
            vao.set_data(vertex_data)
            vao.set_vertex_attribute_pointer(0, 3, GL.GL_FLOAT, 0, 0)
            vao.set_num_indices(num_points)
            vao.draw()
        
        # Draw points (orange color)
        ShaderLib.set_uniform("Colour", 1.0, 0.5, 0.2, 1.0)
        ShaderLib.set_uniform("PointSize", self.point_size)
        with self.point_vao as vao:
            vao.set_data(vertex_data)
            vao.set_vertex_attribute_pointer(0, 3, GL.GL_FLOAT, 0, 0)
            vao.set_num_indices(num_points)
            vao.draw()
        
        ShaderLib.use(None)

    def mouseMoveEvent(self, event: QMouseEvent):
        """Convert mouse position to OpenGL coordinates [-1, 1]."""
        width = self.width()
        height = self.height()
        
        if width == 0 or height == 0:
            return
        
        x = (float(event.position().x()) / width) * 2.0 - 1.0
        y = 1.0 - (float(event.position().y()) / height) * 2.0
        self.mouse_pos = Vec2(x, y)

    def update_simulation(self):
        """Run physics step and refresh display."""
        self.solver.update(self.mouse_pos)
        self.update()

    def set_stiffness(self, stiffness: float):
        self.solver.constraint_threshold = stiffness

    def set_damping(self, damping: float):
        self.solver.damping = damping

    def set_gravity(self, gravity: float):
        self.solver.gravity = gravity

    def set_point_count(self, count: int):
        self.solver.point_count = count

    def set_point_size(self, size: float):
        self.point_size = size
