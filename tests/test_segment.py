from generator.segment import make_segment
from config import MIN_SPACING


def test_counts():
    segment = make_segment(0.5, 0.5, seed=1)

    gap_count = 0
    trap_count = 0

    for obstacle in segment.obstacles:
        if obstacle.kind == "gap":
            gap_count += 1
        elif obstacle.kind == "trap":
            trap_count += 1

    assert gap_count == 2
    assert trap_count == 2


def test_same_seed_same_segment():
    segment1 = make_segment(0.3, 0.8, seed=42)
    segment2 = make_segment(0.3, 0.8, seed=42)

    assert len(segment1.obstacles) == len(segment2.obstacles)

    for i in range(len(segment1.obstacles)):
        obstacle1 = segment1.obstacles[i]
        obstacle2 = segment2.obstacles[i]

        assert obstacle1.kind == obstacle2.kind
        assert obstacle1.start == obstacle2.start
        assert obstacle1.end == obstacle2.end

    traps1 = segment1.traps()
    traps2 = segment2.traps()

    assert len(traps1) == len(traps2)

    for i in range(len(traps1)):
        assert traps1[i].phase == traps2[i].phase


def test_different_seeds_differ():
    orders = []

    for seed in range(20):
        segment = make_segment(0.5, 0.5, seed)

        order = []

        for obstacle in segment.obstacles:
            order.append(obstacle.kind)

        if order not in orders:
            orders.append(order)

    assert len(orders) > 1


def test_spacing_and_order():
    for seed in range(50):
        segment = make_segment(1.0, 1.0, seed)

        for i in range(len(segment.obstacles) - 1):
            previous = segment.obstacles[i]
            next_obstacle = segment.obstacles[i + 1]

            spacing = next_obstacle.start - previous.end

            assert spacing >= MIN_SPACING - 1e-9

        last_obstacle = segment.obstacles[-1]

        final_spacing = segment.finish_x - last_obstacle.end

        assert final_spacing >= MIN_SPACING - 1e-9


def test_difficulty_sets_size():
    segment = make_segment(1.0, 0.0, seed=3)

    for obstacle in segment.obstacles:
        if obstacle.kind == "gap":
            width = obstacle.end - obstacle.start
            assert abs(width - 175.0) < 1e-9
    for trap in segment.traps():
        assert abs(trap.safe_window - 1.2) < 1e-9

def test_gaps_format():
    segment = make_segment(0.5, 0.5, seed=5)
    gaps = segment.gaps()

    for gap in gaps:
        assert len(gap) == 2
        start = gap[0]
        end = gap[1]

        assert start < end

    gap_count = 0

    for obstacle in segment.obstacles:
        if obstacle.kind == "gap":
            gap_count += 1

    assert len(gaps) == gap_count