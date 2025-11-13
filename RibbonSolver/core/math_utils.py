# Purpose: Stores pure mathematical functions.

def lerp(start_value: float, end_value: float, factor: float) -> float:
    """
    Performs linear interpolation between two values.

    :param start_value: The starting value.
    :param end_value: The target value.
    :param factor: The interpolation factor (between 0.0 and 1.0).
    # :return: The interpolated result.
    """
    return start_value + (end_value - start_value) * factor


def lerp_2d(start_pos: tuple, end_pos: tuple, factor: float) -> tuple:
    """
    Performs linear interpolation between two 2D points.

    :param start_pos: The starting 2D point (x1, y1).
    :param end_pos: The target 2D point (x2, y2).
    :param factor: The interpolation factor.
    :return: The interpolated 2D point (x, y).
    """
    # use the lerp function above to interpolate x and y separately.
    x = lerp(start_pos[0], end_pos[0], factor)
    y = lerp(start_pos[1], end_pos[1], factor)
    return (x, y)