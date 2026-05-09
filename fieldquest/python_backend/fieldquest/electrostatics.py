from __future__ import annotations

import itertools
import numpy as np


def _field_from_charge(q, src_pos, position, k, softening):
    r = np.array(position, dtype=float) - np.array(src_pos, dtype=float)
    r2 = float(np.dot(r, r)) + softening**2
    return k * q * r / (r2 ** 1.5)


def electric_field_contributions(charges, position, k=1.0, softening=0.05):
    out = []
    for c in charges:
        out.append(_field_from_charge(c["q"], c["position"], position, k, softening).tolist())
    return out


def electric_field(charges, position, k=1.0, softening=0.05):
    if not charges:
        return [0.0, 0.0, 0.0]
    return np.sum(np.array(electric_field_contributions(charges, position, k, softening), dtype=float), axis=0).tolist()


def electric_potential(charges, position, k=1.0, softening=0.05):
    total = 0.0
    p = np.array(position, dtype=float)
    for c in charges:
        r = p - np.array(c["position"], dtype=float)
        r2 = float(np.dot(r, r)) + softening**2
        total += k * c["q"] / np.sqrt(r2)
    return float(total)


def dipole_moment(charges):
    total = np.zeros(3, dtype=float)
    for c in charges:
        total += c["q"] * np.array(c["position"], dtype=float)
    return total.tolist()


def sample_electric_field_grid(charges, grid_min, grid_max, shape, k=1.0, softening=0.05):
    axes = [np.linspace(grid_min[i], grid_max[i], int(shape[i])) for i in range(3)]
    samples = []
    for x, y, z in itertools.product(*axes):
        pos = [float(x), float(y), float(z)]
        e = electric_field(charges, pos, k, softening)
        mag = float(np.linalg.norm(np.array(e)))
        v = electric_potential(charges, pos, k, softening)
        samples.append({"position": pos, "electric_field": e, "field_magnitude": mag, "potential": v})
    return samples
