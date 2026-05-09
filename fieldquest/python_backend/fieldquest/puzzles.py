from __future__ import annotations

import numpy as np

from .electrostatics import dipole_moment, electric_field, electric_potential


def is_vector_target_hit(a, b, target, tolerance):
    resultant = np.array(a, dtype=float) + np.array(b, dtype=float)
    err = float(np.linalg.norm(resultant - np.array(target, dtype=float)))
    return {"success": err <= tolerance, "resultant": resultant.tolist(), "error": err}


def is_acceleration_target_hit(accel, target_accel, tolerance):
    err = float(np.linalg.norm(np.array(accel) - np.array(target_accel)))
    return {"success": err <= tolerance, "error": err}


def is_work_target_hit(work, target, tolerance):
    err = abs(float(work) - float(target))
    return {"success": err <= tolerance, "error": err}


def is_field_below_threshold(charges, position, threshold, k=1.0, softening=0.05):
    mag = float(np.linalg.norm(np.array(electric_field(charges, position, k, softening))))
    return {"success": mag <= threshold, "field_magnitude": mag}


def is_potential_target_hit(charges, position, target, tolerance, k=1.0, softening=0.05):
    v = electric_potential(charges, position, k, softening)
    return {"success": abs(v - target) <= tolerance, "potential": v}


def is_dipole_direction_target_hit(charges, target_direction, angular_tolerance_degrees):
    p = np.array(dipole_moment(charges), dtype=float)
    t = np.array(target_direction, dtype=float)
    if np.linalg.norm(p) == 0 or np.linalg.norm(t) == 0:
        return {"success": False, "angle_degrees": 180.0}
    cosang = np.clip(np.dot(p, t) / (np.linalg.norm(p) * np.linalg.norm(t)), -1.0, 1.0)
    ang = float(np.degrees(np.arccos(cosang)))
    return {"success": ang <= angular_tolerance_degrees, "angle_degrees": ang}
