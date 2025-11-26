import pytest
from ncca.ngl import Vec2
from RibbonSolver.core.math_utils import lerp, lerp_2d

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

