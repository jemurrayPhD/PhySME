from fieldquest.mechanics import acceleration, work_constant_force


def test_newton_second_law():
    assert acceleration([10, 0, 0], 2.0) == [5.0, 0.0, 0.0]


def test_work_dot_product():
    assert work_constant_force([2, 0, 0], [3, 0, 0]) == 6.0
