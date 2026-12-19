from game.obstacles import *

def test_widths_windows():
    assert gap_width(0)==40 and -(1e-9)< gap_width(1)-175 <1e-9
    assert -1e-9 < trap_safe_window(0)-1.2<1e-9
    assert -(1e-9)< trap_safe_window(1)-0.38 < 1e-9

def test_traps_kill_when_dangerous_and_overlapping():
    trap=TimedTrap(100.0,0.5,0.0)

    assert trap.kills(90.0,0.5)
    assert trap.kills(90.0,1.2)==False
    assert trap.kills(76.0,0.5)==False
    assert trap.kills(160.0,0.5)==False