from game.physics import Player

def run_jump(x0,gaps,max_steps=200):
    p=Player(x0)

    p.step(1,True,gaps)
    t_steps=1
    while((t_steps<max_steps) and p.alive and not p.grounded):
        p.step(1,False,gaps)
        t_steps=t_steps+1

    return p,t_steps

#tests

def test_jump_distance_airtime():
    p,steps=run_jump(0.0,[])

    assert steps==40
    assert -(1e-6) < p.x-160.0 < 1e-6

def test_jump_height():
    p = Player(0.0)

    p.step(0, True, [])
    max_y = p.y

    while not p.grounded:
        p.step(0, False, [])
        max_y = max(max_y, p.y)

    assert -1.0 < max_y - 100.0 < 1.0

def test_walking_into_gap_kills():
    p = Player(0.0)
    for i in range(120):
        p.step(1, False, [(200.0, 240.0)])
    assert p.alive==False

def test_jump_clears_small_gap():
    p, t_steps = run_jump(196.0, [(200.0, 240.0)])
    assert p.alive and p.grounded

def test_hardest_gap_has_narrow_jump_window():
    gaps= [(200.0,375.0)]
    player,steps_ok=run_jump(196.0,gaps)

    assert player.alive

    player,steps2=run_jump(192.0,gaps)
    assert player.alive

    player,steps3=run_jump(188.0,gaps)
    assert player.alive==False