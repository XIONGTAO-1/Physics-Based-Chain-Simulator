# Default parameters for ribbon simulation

# Solver
DEFAULT_LERP_FACTOR = 0.8
DEFAULT_POINT_COUNT = 15

# Window
DEFAULT_WINDOW_WIDTH = 800
DEFAULT_WINDOW_HEIGHT = 600

# Animation loop (~60fps)
UPDATE_TIMER_MS = 16

# Physics - Basic
GRAVITY = -0.004
DAMPING = 0.85
SEGMENT_LENGTH = 0.06

# Physics - Soft Constraint (弹性参数)
CONSTRAINT_THRESHOLD = 1.2      # 触发阈值：超过 segment_length 的倍数才开始修正
POSITION_CORRECTION = 0.7       # 位置修正：每帧修正超出距离的百分比 (0-1)
RADIAL_VELOCITY_REMOVAL = 0.2   # 径向速度移除：约束时移除的径向速度比例 (0-1)
