# Math utilities for physics simulation

from ncca.ngl import Vec2
import math


def lerp(start_value: float, end_value: float, factor: float) -> float:
    """Linear interpolation."""
    return start_value + (end_value - start_value) * factor


def lerp_2d(start_pos: Vec2, end_pos: Vec2, factor: float) -> Vec2:
    """2D linear interpolation using Vec2."""
    return start_pos + (end_pos - start_pos) * factor


def vec2_distance(a: Vec2, b: Vec2) -> float:
    """Euclidean distance between two points."""
    dx = b.x - a.x
    dy = b.y - a.y
    return math.sqrt(dx * dx + dy * dy)


def vec2_normalize(v: Vec2) -> Vec2:
    """Returns unit vector. Zero vector returns zero."""
    length = math.sqrt(v.x * v.x + v.y * v.y)
    if length == 0:
        return Vec2(0.0, 0.0)
    return Vec2(v.x / length, v.y / length)


def vec2_dot(a: Vec2, b: Vec2) -> float:
    """Dot product."""
    return a.x * b.x + a.y * b.y


def project_velocity_radial(velocity: Vec2, direction: Vec2) -> float:
    """Project velocity onto direction (for constraint solving)."""
    return vec2_dot(velocity, direction)