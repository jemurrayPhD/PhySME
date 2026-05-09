from __future__ import annotations

import numpy as np
from fastapi import FastAPI

from . import electrostatics, mechanics, puzzles, vector_math
from .schemas import (
    AccelerationRequest,
    ElectrostaticsGridRequest,
    ElectrostaticsProbeRequest,
    FieldThresholdRequest,
    ForcesRequest,
    MechanicsStepRequest,
    VectorPair,
    VectorTargetRequest,
    WorkRequest,
)

app = FastAPI(title="FieldQuest Backend")


@app.get("/health")
def health():
    return {"status": "ok", "service": "fieldquest-backend"}


@app.post("/vector/add")
def vector_add(req: VectorPair):
    return {"result": vector_math.vec3_add(req.a, req.b)}


@app.post("/vector/analyze")
def vector_analyze(req: VectorPair):
    return {
        "a_magnitude": vector_math.vec3_norm(req.a),
        "b_magnitude": vector_math.vec3_norm(req.b),
        "dot": vector_math.vec3_dot(req.a, req.b),
        "cross": vector_math.vec3_cross(req.a, req.b),
        "a_unit": vector_math.vec3_unit(req.a),
        "b_unit": vector_math.vec3_unit(req.b),
        "projection_a_onto_b": vector_math.vec3_projection(req.a, req.b),
    }


@app.post("/mechanics/net_force")
def mechanics_net_force(req: ForcesRequest):
    return {"net_force": mechanics.net_force(req.forces)}


@app.post("/mechanics/acceleration")
def mechanics_accel(req: AccelerationRequest):
    return {"acceleration": mechanics.acceleration(req.net_force, req.mass)}


@app.post("/mechanics/step")
def mechanics_step(req: MechanicsStepRequest):
    return mechanics.step_newtonian_particle(req.position, req.velocity, req.force, req.mass, req.dt)


@app.post("/energy/work_constant_force")
def energy_work(req: WorkRequest):
    return {"work": mechanics.work_constant_force(req.force, req.displacement)}


@app.post("/electrostatics/probe")
def electro_probe(req: ElectrostaticsProbeRequest):
    charges = [c.model_dump() for c in req.charges]
    e = electrostatics.electric_field(charges, req.position, req.k, req.softening)
    return {
        "electric_field": e,
        "field_magnitude": float(np.linalg.norm(np.array(e))),
        "potential": electrostatics.electric_potential(charges, req.position, req.k, req.softening),
        "contributions": electrostatics.electric_field_contributions(charges, req.position, req.k, req.softening),
    }


@app.post("/electrostatics/sample_grid")
def electro_grid(req: ElectrostaticsGridRequest):
    charges = [c.model_dump() for c in req.charges]
    return {
        "samples": electrostatics.sample_electric_field_grid(
            charges, req.grid_min, req.grid_max, req.shape, req.k, req.softening
        )
    }


@app.post("/puzzles/check_vector_target")
def check_vector_target(req: VectorTargetRequest):
    return puzzles.is_vector_target_hit(req.a, req.b, req.target, req.tolerance)


@app.post("/puzzles/check_field_below_threshold")
def check_field_threshold(req: FieldThresholdRequest):
    charges = [c.model_dump() for c in req.charges]
    return puzzles.is_field_below_threshold(charges, req.position, req.threshold, req.k, req.softening)
