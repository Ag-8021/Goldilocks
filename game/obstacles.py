from config import *

def gap_width(d):
    return GAP_MIN+ GAP_RANGE*d

def trap_safe_window(d):
    return TRAP_SAFE_MAX -TRAP_SAFE_RANGE* d

class TimedTrap:
    def __init__(self,x, d, phase):
        self.start =x
        self.end =x + TRAP_W
        self.safe_window=trap_safe_window(d)
        self.cycle= TRAP_DANGER+self.safe_window
        self.phase=phase

    def is_dangerous(self, t):
        return ((t + self.phase)%self.cycle)<TRAP_DANGER

    def kills(self, player_x, t):
        overlaps = (player_x+PLAYER_W > self.start+1e-9) and (player_x < self.end-1e-9)
        return overlaps and self.is_dangerous(t)