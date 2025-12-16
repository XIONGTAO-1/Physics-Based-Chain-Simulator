# NIE XIONGTAO s5804815@bournemouth.ac.uk

## Question
If I want to add objects like triangles and squares to the OpenGL window and make the Ribbon collide with them, how should I proceed? Can the BBox in ncca.ngl help with this?


## Project Idea

My project is to create a **Physics-Based Chain Simulator**.

The goal is to simulate complex secondary motion (like tails, ribbons, or hair) in real-time. This is a standalone tool built from the ground up, focusing on the core simulation algorithm.

The system will use a lightweight, iterative solver to calculate the physics. The results will be visualized in real-time using an **OpenGL** viewport

## What I am going to use

**Technology Stack:**
- Python 3.13
- PySide6 for the UI framework
- PyOpenGL for Modern OpenGL Core Profile rendering (glClear, glEnable, etc.)
- ncca-ngl library for Vec2 class and graphics utilities
- NumPy for efficient vertex data handling
- pytest for Test-Driven Development (TDD)
- QTimer for animation loop timing

**Data Structure:** 

My "ribbon" is represented as a Python list of `Vec2` objects from ncca-ngl, replacing the original tuple approach for better type safety and cleaner vector operations. Each point also has an associated velocity vector for physics simulation.

**Core Logic - Two-step process on each frame:**

1. **Driver:** The first point (P0) updates based on user input (mouse position, rotation, etc.)

2. **Solver:** Loop through the rest of the chain. Each point applies:
   - Gravity acceleration to velocity
   - Damping factor for air resistance
   - Distance constraints to maintain segment length between adjacent points

**Drawing:** 

The visualization uses **Modern OpenGL (Core Profile)** based rendering:
- **Custom Shaders:** Uses GLSL 4.1 vertex and fragment shaders for rendering
- **VAO/VBO:** Efficiently manages vertex data using `ncca.ngl.SimpleVAO` and `VertexData`
- **Dynamic Updates:** Vertex data is updated every frame using `GL_DYNAMIC_DRAW` from numpy arrays
- Draws both `GL_LINE_STRIP` (ribbon body) and `GL_POINTS` (nodes)

## Initial problem statement


## Project Structure

Here is the current file structure for the project:

```
RibbonSolver/
├── main.py              # Main entry point of the application
├── config.py            # Stores configurations, gravity, damping, segment length
|
├── core/                  # Core solver module (UI-independent)
│   ├── __init__.py
│   ├── ribbon_solver.py   # Contains the RibbonSolver class (uses ncca-ngl Vec2)
│   └── math_utils.py      # Stores core algorithms (uses ncca-ngl Vec2)
|
├── shaders/               # GLSL Shaders
│   ├── ribbon_vertex.glsl
│   └── ribbon_fragment.glsl
|
└── ui/                    # All UI and drawing-related code
    ├── __init__.py
    ├── main_window.py     # The main window (PySide6), handles overall layout
    ├── opengl_widget.py   # The core OpenGL canvas (PyOpenGL + ncca-ngl)
    └── controls_widget.py # Panel containing controls like sliders

└── tests/
    ├── test_ui.py
    ├── test_ribbon_solver.py
    └── test_math_utils.py
```

## Some Markdown things.

Lists

1. item

A table is done in ascii


| thing | Value 1 | value2|


code uses``` to escape code blocks

```python
def function():
    return"function"
```
image use ![](path to image)
