from __future__ import annotations

import numpy as np

from .vector_math import vec3_dot, vec3_norm


def net_force(forces):
    if not forces:
        return [0.0, 0.0, 0.0]
    return np.sum(np.array(forces, dtype=float), axis=0).tolist()


def acceleration(net_force, mass):
    if mass <= 0:
        raise ValueError("mass must be > 0")
    return (np.array(net_force, dtype=float) / float(mass)).tolist()


def kinetic_friction(mu_k, normal_force_mag, velocity):
    speed = vec3_norm(velocity)
    if speed == 0.0:
        return [0.0, 0.0, 0.0]
    direction = -np.array(velocity, dtype=float) / speed
    return (mu_k * normal_force_mag * direction).tolist()


def step_newtonian_particle(position, velocity, force, mass, dt):
    a = np.array(acceleration(force, mass), dtype=float)
    v0 = np.array(velocity, dtype=float)
    p0 = np.array(position, dtype=float)
    v1 = v0 + a * dt
    p1 = p0 + v1 * dt
    return {"position": p1.tolist(), "velocity": v1.tolist(), "acceleration": a.tolist()}


def work_constant_force(force, displacement):
    return vec3_dot(force, displacement)


def kinetic_energy(mass, speed):
    return 0.5 * float(mass) * float(speed) ** 2


def gravitational_potential_energy(mass, g, height):
    return float(mass) * float(g) * float(height)


def spring_potential_energy(k, x):
    return 0.5 * float(k) * float(x) ** 2
