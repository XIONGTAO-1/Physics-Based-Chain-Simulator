from .math_utils import lerp_2d


class RibbonSolver:

    def __init__(self, point_count: int, lerp_factor: float, initial_pos: tuple = (0.0, 0.0)):
        print(f"Solver created: point_count={point_count}, lerp_factor={lerp_factor}")
        self.lerp_factor = lerp_factor
        self.point_count = point_count
        self.points = [initial_pos] * point_count

    def update(self, driver_pos: tuple):
        if not self.points:
            return

        # Update the head (driver) position
        self.points[0] = driver_pos

        for i in range(1, self.point_count):
            target_pos = self.points[i - 1]

            current_pos = self.points[i]

            new_pos = lerp_2d(current_pos, target_pos, self.lerp_factor)

            self.points[i] = new_pos

    def get_points(self) -> list[tuple]:
        return self.points

    def set_lerp_factor(self, factor: float):
        """
        Allows ui controls (like sliders) to update the interpolation factor at runtime.
        """
        self.lerp_factor = max(0.0, min(factor, 1.0))

    def set_point_count(self, count: int):
        count = max(2, count)  # At least 2 points are needed

        if count == self.point_count:
            return

        if count > self.point_count:
            last_pos = self.points[-1]
            diff = count - self.point_count
            self.points.extend([last_pos] * diff)
        else:
            self.points = self.points[:count]

        self.point_count = count