# Purpose: Stores pure mathematical functions.

from ncca.ngl import Vec2


def lerp(start_value: float, end_value: float, factor: float) -> float:
    """
    Performs linear interpolation between two values.

    :param start_value: The starting value.
    :param end_value: The target value.
    :param factor: The interpolation factor (between 0.0 and 1.0).
    :return: The interpolated result.
    """
    return start_value + (end_value - start_value) * factor


def lerp_2d(start_pos: Vec2, end_pos: Vec2, factor: float) -> Vec2:
    """
    Performs linear interpolation between two 2D points.

    :param start_pos: The starting 2D point as Vec2.
    :param end_pos: The target 2D point as Vec2.
    :param factor: The interpolation factor (between 0.0 and 1.0).
    :return: The interpolated 2D point as Vec2.
    """
    # Using Vec2's built-in vector operations for cleaner code
    return start_pos + (end_pos - start_pos) * factor