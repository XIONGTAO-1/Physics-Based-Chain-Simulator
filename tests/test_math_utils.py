import pytest
from RibbonSolver.core.math_utils import lerp, lerp_2d

def test_lerp():
    assert lerp(0, 10, 0.5) == 5.0
    assert lerp(0, 10, 0.0) == 0.0
    assert lerp(0, 10, 1.0) == 10.0
    assert lerp(10, 0, 0.5) == 5.0

def test_lerp_2d():
    assert lerp_2d((0, 0), (10, 10), 0.5) == (5.0, 5.0)
    assert lerp_2d((0, 0), (10, 20), 0.5) == (5.0, 10.0)
