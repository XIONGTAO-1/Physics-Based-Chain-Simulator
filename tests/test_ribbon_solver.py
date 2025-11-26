import pytest
from ncca.ngl import Vec2
from RibbonSolver.core.ribbon_solver import RibbonSolver

def test_solver_initialization():
    solver = RibbonSolver(point_count=5, lerp_factor=0.5, initial_pos=Vec2(10, 10))
    assert len(solver.get_points()) == 5
    assert solver.get_points()[0].x == 10 and solver.get_points()[0].y == 10
    assert solver.get_points()[-1].x == 10 and solver.get_points()[-1].y == 10

def test_solver_update_moves_head():
    solver = RibbonSolver(point_count=2, lerp_factor=0.5, initial_pos=Vec2(0, 0))
    # Update with a new driver position
    solver.update(Vec2(10, 10))
    
    points = solver.get_points()
    # The head (index 0) should move to the driver position immediately
    assert points[0].x == 10 and points[0].y == 10

def test_solver_update_moves_tail():
    solver = RibbonSolver(point_count=2, lerp_factor=0.5, initial_pos=Vec2(0, 0))
    # First update: head moves to (10, 0), tail should interpolate towards head's OLD position? 
    # Or head's NEW position?
    # Usually in these solvers:
    # Head = driver
    # Point[i] lerps towards Point[i-1]
    
    solver.update(Vec2(10, 0))
    points = solver.get_points()
    assert points[0].x == 10 and points[0].y == 0
    # Tail (index 1) was at (0,0). Target is Head (index 0) which IS NOW (10,0).
    # So Tail should lerp from (0,0) to (10,0) with factor 0.5 -> (5,0)
    assert points[1].x == 5.0 and points[1].y == 0.0

def test_set_point_count():
    solver = RibbonSolver(point_count=5, lerp_factor=0.5)
    solver.set_point_count(3)
    assert len(solver.get_points()) == 3
    
    solver.set_point_count(6)
    assert len(solver.get_points()) == 6

