# NIE XIONGTAO s5804815@bournemouth.ac.uk

## Project Idea

My project is to create a **Physics-Based Chain Simulator**.

The goal is to simulate complex secondary motion (like tails, ribbons, or hair) in real-time. This is a standalone tool built from the ground up, focusing on the core simulation algorithm.

The system will use a lightweight, iterative solver to calculate the physics. The results will be visualized in real-time using an **OpenGL** viewport

## What I am going to use

I'll use Python 3 and PyOpenGL for the 2D drawing.

Data: My "ribbon" will just be a Python list of 2D points (x, y).

Core Logic: It's a two-step process on each frame:

Driver: The first point (P0) rotates based on user input.

Solver: I'll loop through the rest of the list. Each point (P1, P2, etc.) will Lerp (linearly interpolate) from its old position towards the new position of the point right before it.

Drawing: I'll use PyOpenGL's GL_LINE_STRIP to simply connect all the points in the list and draw the final chain.

## Initial problem statement


## Initial Design

Here is the planned file structure for the project:

```
RibbonSolver/
├── main.py              # Main entry point of the application
├── config.py            # Stores configurations, e.g., default ribbon length, default Lerp factor
|
├── core/                  # Core solver module (UI-independent)
│   ├── __init__.py
│   ├── ribbon_solver.py   # Contains the RibbonSolver class
│   └── math_utils.py      # Stores core algorithms, like the lerp function
|
└── ui/                    # All UI and drawing-related code
│   ├── __init__.py
│   ├── main_window.py     # The main window (PySide2), handles overall layout
│   ├── opengl_widget.py   # The core OpenGL canvas (PyOpenGL)
│   └── controls_widget.py # Panel containing controls like sliders
|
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
