#Player and time configs
DT = 1 / 60
PLAYER_W = 24
PLAYER_H = 32
RUN_SPEED = 240.0      # px/s
GRAVITY = 1800.0       # px/s^2
JUMP_V = 600.0         # px/s
GROUND_EPS = 1e-9

#Obstacle difficulties and configs
GAP_MIN = 40.0         # at difficulty 0
GAP_RANGE = 135.0      # width = 40+ 135d
TRAP_W = 60.0
TRAP_DANGER = 1.0      #seconds
TRAP_SAFE_MAX = 1.2    #safe window=1.2 - 0.82d
TRAP_SAFE_RANGE = 0.82

# Segment configs
OBSTACLES_PER_SEGMENT = 4
MIN_SPACING = 200.0
SPACING_JITTER=60.0