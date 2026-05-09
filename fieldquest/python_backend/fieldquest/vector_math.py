from __future__ import annotations

import numpy as np


def _arr(a):
    return np.array(a, dtype=float)


def vec3_add(a, b):
    return (_arr(a) + _arr(b)).tolist()


def vec3_sub(a, b):
    return (_arr(a) - _arr(b)).tolist()


def vec3_dot(a, b):
    return float(np.dot(_arr(a), _arr(b)))


def vec3_cross(a, b):
    return np.cross(_arr(a), _arr(b)).tolist()


def vec3_norm(a):
    return float(np.linalg.norm(_arr(a)))


def vec3_unit(a):
    arr = _arr(a)
    mag = np.linalg.norm(arr)
    if mag == 0.0:
        return [0.0, 0.0, 0.0]
    return (arr / mag).tolist()


def vec3_projection(a, b):
    b_arr = _arr(b)
    denom = np.dot(b_arr, b_arr)
    if denom == 0.0:
        return [0.0, 0.0, 0.0]
    return ((np.dot(_arr(a), b_arr) / denom) * b_arr).tolist()


def distance(a, b):
    return vec3_norm(vec3_sub(a, b))
