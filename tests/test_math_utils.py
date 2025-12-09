import pytest
import math
from ncca.ngl import Vec2
from RibbonSolver.core.math_utils import (
    lerp, lerp_2d,
    vec2_distance, vec2_normalize, vec2_dot,
    project_velocity_radial, apply_distance_constraint
)

def test_lerp():
    assert lerp(0, 10, 0.5) == 5.0
    assert lerp(0, 10, 0.0) == 0.0
    assert lerp(0, 10, 1.0) == 10.0
    assert lerp(10, 0, 0.5) == 5.0

def test_lerp_2d():
    result1 = lerp_2d(Vec2(0, 0), Vec2(10, 10), 0.5)
    assert result1.x == 5.0 and result1.y == 5.0
    
    result2 = lerp_2d(Vec2(0, 0), Vec2(10, 20), 0.5)
    assert result2.x == 5.0 and result2.y == 10.0


def test_vec2_distance():
    assert vec2_distance(Vec2(0, 0), Vec2(3, 0)) == 3.0
    assert vec2_distance(Vec2(0, 0), Vec2(0, 4)) == 4.0
    assert vec2_distance(Vec2(0, 0), Vec2(3, 4)) == 5.0  # 3-4-5 triangle
    assert vec2_distance(Vec2(5, 5), Vec2(5, 5)) == 0.0


def test_vec2_normalize():
    result = vec2_normalize(Vec2(5, 0))
    assert abs(result.x - 1.0) < 0.0001 and abs(result.y) < 0.0001
    
    result = vec2_normalize(Vec2(0, 3))
    assert abs(result.x) < 0.0001 and abs(result.y - 1.0) < 0.0001
    
    result = vec2_normalize(Vec2(1, 1))
    expected = 1.0 / math.sqrt(2)
    assert abs(result.x - expected) < 0.0001 and abs(result.y - expected) < 0.0001
    
    result = vec2_normalize(Vec2(0, 0))
    assert result.x == 0.0 and result.y == 0.0


def test_vec2_dot():
    assert vec2_dot(Vec2(1, 0), Vec2(0, 1)) == 0.0  # perpendicular
    assert vec2_dot(Vec2(2, 0), Vec2(3, 0)) == 6.0
    assert vec2_dot(Vec2(1, 2), Vec2(3, 4)) == 11.0


def test_project_velocity_radial():
    assert project_velocity_radial(Vec2(5, 0), Vec2(1, 0)) == 5.0
    assert project_velocity_radial(Vec2(-3, 0), Vec2(1, 0)) == -3.0
    assert project_velocity_radial(Vec2(0, 5), Vec2(1, 0)) == 0.0  # perpendicular


def test_apply_distance_constraint():
    anchor = Vec2(0, 0)
    max_dist = 5.0
    
    # Within constraint
    pos, constrained = apply_distance_constraint(Vec2(3, 0), anchor, max_dist)
    assert not constrained
    assert pos.x == 3.0
    
    # At boundary
    pos, constrained = apply_distance_constraint(Vec2(5, 0), anchor, max_dist)
    assert not constrained
    
    # Beyond constraint - should snap back
    pos, constrained = apply_distance_constraint(Vec2(10, 0), anchor, max_dist)
    assert constrained
    assert abs(pos.x - 5.0) < 0.0001
    assert abs(pos.y) < 0.0001
    
    # Diagonal
    pos, constrained = apply_distance_constraint(Vec2(10, 10), anchor, max_dist)
    assert constrained
    distance = math.sqrt(pos.x * pos.x + pos.y * pos.y)
    assert abs(distance - max_dist) < 0.0001
