from ncca.ngl import Vec2
import RibbonSolver.config as config
from .math_utils import vec2_distance, vec2_normalize, project_velocity_radial, apply_distance_constraint
import math


class RibbonSolver:
    """
    Verlet-style ribbon solver with gravity, damping and distance constraints.
    Head follows mouse, tail points simulate physics.
    """

    def __init__(self, point_count: int, lerp_factor: float, initial_pos: Vec2 | None = None):
        if initial_pos is None:
            initial_pos = Vec2(0.0, 0.0)
        
        print(f"Solver created: point_count={point_count}, lerp_factor={lerp_factor}")
        self._lerp_factor = lerp_factor
        self._point_count = point_count
        self._points = [Vec2(initial_pos.x, initial_pos.y) for _ in range(point_count)]
        self._velocities = [Vec2(0.0, 0.0) for _ in range(point_count)]
        self._gravity = config.GRAVITY
        self._damping = config.DAMPING
        self._segment_length = config.SEGMENT_LENGTH

    
    @property
    def points(self) -> list[Vec2]:
        return self._points
    
    @property
    def velocities(self) -> list[Vec2]:
        return self._velocities
    
    @property
    def point_count(self) -> int:
        return self._point_count
    
    @point_count.setter
    def point_count(self, count: int):
        count = max(2, count)

        if count == self._point_count:
            return

        if count > self._point_count:
            last_pos = self._points[-1]
            diff = count - self._point_count
            self._points.extend([Vec2(last_pos.x, last_pos.y) for _ in range(diff)])
            self._velocities.extend([Vec2(0.0, 0.0) for _ in range(diff)])
        else:
            self._points = self._points[:count]
            self._velocities = self._velocities[:count]

        self._point_count = count
    
    @property
    def lerp_factor(self) -> float:
        return self._lerp_factor
    
    @lerp_factor.setter
    def lerp_factor(self, factor: float):
        self._lerp_factor = max(0.0, min(factor, 1.0))
    
    @property
    def gravity(self) -> float:
        return self._gravity
    
    @gravity.setter
    def gravity(self, value: float):
        self._gravity = value
    
    @property
    def damping(self) -> float:
        return self._damping
    
    @damping.setter
    def damping(self, value: float):
        self._damping = max(0.0, min(value, 1.0))
    
    @property
    def segment_length(self) -> float:
        return self._segment_length
    
    @segment_length.setter
    def segment_length(self, length: float):
        self._segment_length = max(0.01, length)

    
    def update(self, driver_pos: Vec2):
        """Main simulation step. Head follows driver, rest simulates physics."""
        if not self._points:
            return

        # Head = driver position
        self._points[0] = Vec2(driver_pos.x, driver_pos.y)
        self._velocities[0] = Vec2(0.0, 0.0)

        for i in range(1, self._point_count):
            # Gravity
            self._velocities[i] = Vec2(
                self._velocities[i].x,
                self._velocities[i].y + self._gravity
            )
            
            # Damping
            self._velocities[i] = Vec2(
                self._velocities[i].x * self._damping,
                self._velocities[i].y * self._damping
            )
            
            # Integrate position
            self._points[i] = Vec2(
                self._points[i].x + self._velocities[i].x,
                self._points[i].y + self._velocities[i].y
            )
            
            # Distance constraint
            self._apply_distance_constraint(i)

    def _apply_distance_constraint(self, index: int):
        """Soft constraint with stretch tolerance. Corrects at threshold x segment length."""
        prev_point = self._points[index - 1]
        curr_point = self._points[index]
        
        dx = curr_point.x - prev_point.x
        dy = curr_point.y - prev_point.y
        distance = math.sqrt(dx * dx + dy * dy)
        
        max_length = self._segment_length * config.CONSTRAINT_THRESHOLD
        
        if distance > max_length and distance > 0.0001:
            nx = dx / distance
            ny = dy / distance
            
            excess = distance - max_length
            correction = excess * config.POSITION_CORRECTION
            
            self._points[index] = Vec2(
                curr_point.x - nx * correction,
                curr_point.y - ny * correction
            )
            
            # Reduce radial velocity to prevent oscillation
            vel = self._velocities[index]
            radial_vel = vel.x * nx + vel.y * ny
            
            if radial_vel > 0:
                self._velocities[index] = Vec2(
                    vel.x - radial_vel * nx * config.RADIAL_VELOCITY_REMOVAL,
                    vel.y - radial_vel * ny * config.RADIAL_VELOCITY_REMOVAL
                )
        
        # Kill tiny velocities
        vel = self._velocities[index]
        speed = math.sqrt(vel.x * vel.x + vel.y * vel.y)
        if speed < 0.0001:
            self._velocities[index] = Vec2(0.0, 0.0)

    def get_points(self) -> list[Vec2]:
        return self._points

    def set_lerp_factor(self, factor: float):
        self.lerp_factor = factor

    def set_point_count(self, count: int):
        self.point_count = count
    
    def set_gravity(self, gravity: float):
        self.gravity = gravity
    
    def set_damping(self, damping: float):
        self.damping = damping
    
    def set_segment_length(self, length: float):
        self.segment_length = length
