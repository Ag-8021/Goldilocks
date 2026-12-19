import random
from dataclasses import dataclass
from typing import List, Optional
from config import MIN_SPACING, SPACING_JITTER
from game.obstacles import gap_width, TimedTrap

START_X = 0.0
FIRST_OBSTACLE_X = 200.0

@dataclass
class Obstacle:
    kind: str #"gap" or "trap"
    start: float
    end: float
    difficulty: float
    trap: Optional[TimedTrap] = None


@dataclass
class Segment:
    obstacles: List[Obstacle]
    finish_x: float
    seed: int

    def gaps(self):
        #gaps entered as a list [(start,end)...]
        return [(o.start, o.end) for o in self.obstacles if o.kind == "gap"]

    def traps(self):
        return [o.trap for o in self.obstacles if o.kind == "trap"]


def make_segment(d_gap, d_trap, seed, kinds=("gap", "gap", "trap", "trap")):
    rng = random.Random(seed)
    order = list(kinds)
    rng.shuffle(order)

    obstacles = []
    x = FIRST_OBSTACLE_X
    for kind in order:
        if kind == "gap":
            w = gap_width(d_gap)
            obstacles.append(Obstacle("gap", x, x + w, d_gap))
        else:
            trap = TimedTrap(x, d_trap, 0.0)
            trap.phase = rng.uniform(0.0, trap.cycle)
            obstacles.append(Obstacle("trap", trap.start, trap.end, d_trap, trap))
        end = obstacles[-1].end
        x = end + MIN_SPACING + rng.uniform(0.0, SPACING_JITTER)

    finish_x = obstacles[-1].end + MIN_SPACING
    return Segment(obstacles, finish_x, seed)