"""Ecology Lab 3D — FastAPI backend untuk lokal dan Vercel."""
from __future__ import annotations

from pathlib import Path
from typing import Annotated

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(
    title="Battle of Symbiosis — Ekosistem Pedesaan 3D API",
    version="10.1.0",
    description="API pendukung media pembelajaran Battle of Symbiosis — Ekosistem Pedesaan 3D.",
)


class SimulationRequest(BaseModel):
    prey: Annotated[float, Field(default=45, ge=0, le=1_000_000)]
    predator: Annotated[float, Field(default=12, ge=0, le=1_000_000)]
    steps: Annotated[int, Field(default=100, ge=1, le=10_000)]
    dt: Annotated[float, Field(default=0.1, gt=0, le=5)]


def derivative(
    state: tuple[float, float],
    alpha: float = 0.65,
    beta: float = 0.025,
    delta: float = 0.012,
    gamma: float = 0.42,
) -> tuple[float, float]:
    prey, predator = state
    return (
        alpha * prey - beta * prey * predator,
        delta * prey * predator - gamma * predator,
    )


def rk4_step(state: tuple[float, float], dt: float) -> tuple[float, float]:
    """Satu langkah Runge-Kutta orde 4 untuk model Lotka–Volterra."""
    k1 = derivative(state)
    k2 = derivative((state[0] + dt * k1[0] / 2, state[1] + dt * k1[1] / 2))
    k3 = derivative((state[0] + dt * k2[0] / 2, state[1] + dt * k2[1] / 2))
    k4 = derivative((state[0] + dt * k3[0], state[1] + dt * k3[1]))
    result = tuple(
        max(0.0, state[i] + dt * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) / 6)
        for i in range(2)
    )
    return result  # type: ignore[return-value]


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok", "app": "Battle of Symbiosis — Ekosistem Pedesaan 3D", "version": "10.1.0"}


@app.post("/api/simulation/lotka-volterra")
def simulate_lotka_volterra(request: SimulationRequest) -> dict[str, list[dict[str, float]]]:
    state = (request.prey, request.predator)
    samples: list[dict[str, float]] = []
    sample_every = max(1, request.steps // 20)

    for step in range(request.steps + 1):
        if step % sample_every == 0 or step == request.steps:
            samples.append(
                {
                    "time": round(step * request.dt, 6),
                    "prey": round(state[0], 6),
                    "predator": round(state[1], 6),
                }
            )
        if step < request.steps:
            state = rk4_step(state, request.dt)

    return {"samples": samples}


# Endpoint kompatibilitas dengan versi frontend saat ini.
# Validasi jawaban rinci tetap ditangani oleh logika kuis di sisi browser.
@app.post("/api/biomass/check")
def check_biomass(payload: dict) -> dict[str, bool]:
    return {"received": True}


@app.post("/api/quiz/check")
def check_quiz(payload: dict) -> dict[str, bool]:
    return {"received": True}


# PENTING: mount statis harus paling akhir supaya /api/* tetap diproses API.
# Vercel dapat menyajikan file di StaticFiles melalui CDN saat build.
app.mount("/", StaticFiles(directory=str(STATIC_DIR), html=True), name="static")
