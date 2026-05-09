from fieldquest.electrostatics import electric_field, electric_potential


def test_single_charge_potential():
    charges = [{"q": 1.0, "position": [0.0, 0.0, 0.0]}]
    assert electric_potential(charges, [1.0, 0.0, 0.0], k=1.0, softening=0.0) == 1.0


def test_field_direction_positive_charge():
    charges = [{"q": 1.0, "position": [0.0, 0.0, 0.0]}]
    e = electric_field(charges, [1.0, 0.0, 0.0], k=1.0, softening=0.0)
    assert e[0] > 0 and abs(e[1]) < 1e-9 and abs(e[2]) < 1e-9


def test_symmetry_cancellation_equal_charges():
    charges = [{"q": 1.0, "position": [-1.0, 0.0, 0.0]}, {"q": 1.0, "position": [1.0, 0.0, 0.0]}]
    e = electric_field(charges, [0.0, 0.0, 0.0], k=1.0, softening=0.0)
    assert abs(e[0]) < 1e-9 and abs(e[1]) < 1e-9 and abs(e[2]) < 1e-9
