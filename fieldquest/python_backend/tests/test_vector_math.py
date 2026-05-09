from fieldquest.vector_math import vec3_add, vec3_cross, vec3_dot, vec3_projection, vec3_unit


def test_vector_addition():
    assert vec3_add([1, 2, 3], [4, 5, 6]) == [5.0, 7.0, 9.0]


def test_dot_product():
    assert vec3_dot([1, 0, 0], [0, 1, 0]) == 0.0


def test_cross_product():
    assert vec3_cross([1, 0, 0], [0, 1, 0]) == [0.0, 0.0, 1.0]


def test_projection():
    assert vec3_projection([1, 1, 0], [1, 0, 0]) == [1.0, 0.0, 0.0]


def test_unit_zero_vector():
    assert vec3_unit([0, 0, 0]) == [0.0, 0.0, 0.0]
