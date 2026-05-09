from __future__ import annotations

from pydantic import BaseModel, Field


class VectorPair(BaseModel):
    a: list[float] = Field(min_length=3, max_length=3)
    b: list[float] = Field(min_length=3, max_length=3)


class ForcesRequest(BaseModel):
    forces: list[list[float]]


class AccelerationRequest(BaseModel):
    net_force: list[float] = Field(min_length=3, max_length=3)
    mass: float


class MechanicsStepRequest(BaseModel):
    position: list[float] = Field(min_length=3, max_length=3)
    velocity: list[float] = Field(min_length=3, max_length=3)
    force: list[float] = Field(min_length=3, max_length=3)
    mass: float
    dt: float


class WorkRequest(BaseModel):
    force: list[float] = Field(min_length=3, max_length=3)
    displacement: list[float] = Field(min_length=3, max_length=3)


class Charge(BaseModel):
    q: float
    position: list[float] = Field(min_length=3, max_length=3)


class ElectrostaticsProbeRequest(BaseModel):
    charges: list[Charge]
    position: list[float] = Field(min_length=3, max_length=3)
    k: float = 1.0
    softening: float = 0.05


class ElectrostaticsGridRequest(BaseModel):
    charges: list[Charge]
    grid_min: list[float] = Field(min_length=3, max_length=3)
    grid_max: list[float] = Field(min_length=3, max_length=3)
    shape: list[int] = Field(min_length=3, max_length=3)
    k: float = 1.0
    softening: float = 0.05


class VectorTargetRequest(VectorPair):
    target: list[float] = Field(min_length=3, max_length=3)
    tolerance: float = 0.1


class FieldThresholdRequest(BaseModel):
    charges: list[Charge]
    position: list[float] = Field(min_length=3, max_length=3)
    threshold: float
    k: float = 1.0
    softening: float = 0.05
