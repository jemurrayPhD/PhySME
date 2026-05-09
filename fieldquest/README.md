# FieldQuest Prototype

FieldQuest is a prototype educational physics game with a Godot 4 frontend and a local FastAPI backend.

## Features
- Physics I refresher shell: vectors, Newton's laws, and work/energy lesson tabs/objectives.
- Electrostatics sandbox shell with "Cancel the Field" puzzle messaging.
- FastAPI backend for vector math, mechanics, energy work, electrostatics probing/sampling, and puzzle checks.
- Mock GDScript backend fallback when Python server is offline.

## Setup and run
1. Create Python environment:
   `python -m venv .venv`
2. Activate environment:
   - Windows: `.venv\Scripts\activate`
   - macOS/Linux: `source .venv/bin/activate`
3. Install dependencies:
   `cd python_backend`
   `pip install -r requirements.txt`
4. Run tests:
   `pytest`
5. Start backend:
   `uvicorn fieldquest.server:app --reload --host 127.0.0.1 --port 8765`
6. Open Godot:
   - Launch Godot 4
   - Import `godot/project.godot`
   - Run `Main.tscn`
7. If backend is down, Godot should fall back to `mock_backend.gd` with reduced features.

## Manual Godot assembly notes
The included `.tscn` files are minimal skeleton scenes. Expand them in-editor by adding:
- 3D coordinate grid, draggable vectors/charges, probe, and arrow visuals.
- Lesson/objective/hints panels with concept/equation/objective/success explanation text.
- Reusable vector arrow scene and pooled field-arrow instances.

## API overview
- `GET /health`
- `POST /vector/add`, `/vector/analyze`
- `POST /mechanics/net_force`, `/mechanics/acceleration`, `/mechanics/step`
- `POST /energy/work_constant_force`
- `POST /electrostatics/probe`, `/electrostatics/sample_grid`
- `POST /puzzles/check_vector_target`, `/puzzles/check_field_below_threshold`

## Future TODOs
- Gauss's law flux puzzles.
- Equipotential contours/surfaces.
- Finite-difference Laplace/Poisson solver.
- Circuits module.
- Magnetostatics module.
- Field-line integration.
- Instructor-authored puzzle files in JSON/TOML.
- Package backend with PyInstaller.
- Migrate performance-critical kernels to Rust later.
