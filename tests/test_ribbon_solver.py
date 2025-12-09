import pytest
import math
from ncca.ngl import Vec2
from RibbonSolver.core.ribbon_solver import RibbonSolver

def test_solver_initialization():
    solver = RibbonSolver(point_count=5, lerp_factor=0.5, initial_pos=Vec2(10, 10))
    assert len(solver.get_points()) == 5
    assert solver.get_points()[0].x == 10 and solver.get_points()[0].y == 10
    assert solver.get_points()[-1].x == 10 and solver.get_points()[-1].y == 10

def test_solver_update_moves_head():
    solver = RibbonSolver(point_count=2, lerp_factor=0.5, initial_pos=Vec2(0, 0))
    solver.update(Vec2(10, 10))
    
    points = solver.get_points()
    assert points[0].x == 10 and points[0].y == 10

def test_solver_update_moves_tail():
    solver = RibbonSolver(point_count=2, lerp_factor=0.5, initial_pos=Vec2(0, 0))
    
    # Run multiple updates to let constraint converge
    for _ in range(100):
        solver.update(Vec2(10, 0))
    
    points = solver.get_points()
    
    assert points[0].x == 10 and points[0].y == 0
    
    # After many iterations, tail should settle near constraint distance
    dx = points[1].x - points[0].x
    dy = points[1].y - points[0].y
    distance = math.sqrt(dx * dx + dy * dy)
    # Allow 1.5x segment length (soft constraint allows some stretch)
    import RibbonSolver.config as config
    assert distance <= config.SEGMENT_LENGTH * 1.5

def test_set_point_count():
    solver = RibbonSolver(point_count=5, lerp_factor=0.5)
    solver.set_point_count(3)
    assert len(solver.get_points()) == 3
    
    solver.set_point_count(6)
    assert len(solver.get_points()) == 6
