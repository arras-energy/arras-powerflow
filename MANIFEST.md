# MANIFEST

Map of the `arras-energy/arras-powerflow` repository. Every tracked file is
covered by one row or glob below; check with
`python3 .github/check_manifest.py`. Update this file in the same PR that
adds, moves, or deletes a file.

## Start here

1. `CLAUDE.md` — conventions and working rules
2. `DESIGN.md` — decisions (group 12 keeps its `arras` numbers)
3. `src/powerflow/__init__.py` — package docs, `load()`, `CLASSES`, the event handlers
4. `src/powerflow/README.md` — class hierarchy and class table
5. `src/powerflow/_module.py` and `src/powerflow/solver.py` — how a time step is solved
6. `src/powerflow/_common.py` — constants, messages, state, `BEHAVIORS`, `isa()`; values come from `arras._values`

## Task index

- Change a class's properties or behavior: the class module (`src/powerflow/<class>.py`, `PROPERTIES`), its docstring and its decision in `DESIGN.md`; tests in `src/powerflow/_test/test_powerflow_<topic>.py`; then run `src/powerflow/_validate/validate_classes.py` and update `_validate/README.md` and `EXPECTED` in `_test/test_validate_classes.py`
- Add a class or a behavior: `src/powerflow/<class>.py` derived from `Node`, `Link`, or `Line`, `CLASSES` in `src/powerflow/__init__.py` (registration order of gridlabd's `init.cpp`), `_common.BEHAVIORS`, `MODULES` and the class list in `_test/test_powerflow_module.py`, `ORDER` in `_validate/extract_classes.py`
- Change how the network is built or solved: `src/powerflow/_module.py`, `src/powerflow/solver.py` (decisions 12.3 to 12.5); tests `test_powerflow_solver.py`, `test_powerflow_flows.py`
- Add or change a global: `load()` in `src/powerflow/__init__.py`, the package docstring, `test_load` in `_test/test_powerflow_module.py`
- Change a property read/write helper or local time: in `arras-energy/arras` (`arras._values`, `arras._core`; decision 1.1); the PYPOWER solver: in `arras-energy/arras-pypower` (`pypower._pypower`; decision 1.11)
- Change what `generators`, `commercial`, or `residential` rely on (meter accumulators, `residential_nominal_current_X`, `_common.isa()`): here and in those repositories together (decision 1.2)
- Update a data file gridlabd installs with the module: `src/powerflow/data/` and its README (package data, `pyproject.toml`)
- Port a gridlabd autotest: `src/powerflow/_test/data/` and its `README.md` (decision 12.10)
- Re-extract the gridlabd classes: `src/powerflow/_validate/extract_classes.py` on a gridlabd checkout; `src/powerflow/_validate/README.md`
- Update docs: the docstrings (pdoc), `README.md` (its examples are doctests), `src/powerflow/README.md`
- Update the data dictionary after a class, property, or global changes: `python3 .github/datamodel.py` (writes `DATAMODEL.json` and `DATAMODEL.md`; `REFERENCES` in it names the classes each `object` property refers to)
- Release: `pyproject.toml` version; see the eudoxys-package checklist

## Package

| Path | Purpose | Notes |
|---|---|---|
| `src/powerflow/__init__.py` | package docs, `load()`, `classes()`, the event handlers, `CLASSES` | pdoc landing page; entry point `powerflow:load`; tested by `_test/test_powerflow_module.py` |
| `src/powerflow/README.md` | class hierarchy diagram and class table | |
| `src/powerflow/_base.py` | `PowerflowClass`: registration | private |
| `src/powerflow/_common.py` | constants, messages, per-object state, `BEHAVIORS`, `isa()`; value helpers from `arras._values` | private; `isa()` used by `arras-generators` and `arras-commercial` |
| `src/powerflow/_module.py` | `ModuleState`, the module solvers, the network of the model's nodes and links | private; tested by `test_powerflow_flows.py` and the class tests |
| `src/powerflow/solver.py` | `Network`, `solve()`: three-phase network solved by PYPOWER (NR, FD_XB, FD_BX, DC) | 718 lines; tested by `test_powerflow_solver.py` |
| `src/powerflow/powerflow_object.py` | `PowerflowObject`: class `powerflow_object` (abstract) | |
| `src/powerflow/node.py`, `src/powerflow/link.py` | `Node`, `Link`: the base behavior classes | tested by `test_powerflow_module.py`, `test_powerflow_flows.py` |
| `src/powerflow/fuse.py`, `src/powerflow/switch.py`, `src/powerflow/recloser.py`, `src/powerflow/sectionalizer.py`, `src/powerflow/series_reactor.py` | switching devices and series reactors | tested by `test_powerflow_fuse.py`, `test_powerflow_switch.py`, `test_powerflow_series_reactor.py` |
| `src/powerflow/line.py`, `src/powerflow/overhead_line.py`, `src/powerflow/underground_line.py`, `src/powerflow/triplex_line.py` | lines: pi model, Carson's equations, triplex | tested by `test_powerflow_line.py`, `test_powerflow_line_subclasses.py`, `test_powerflow_triplex.py` |
| `src/powerflow/transformer.py`, `src/powerflow/regulator.py` | transformers and regulators (admittance, tap control) | tested by `test_powerflow_transformer.py` |
| `src/powerflow/capacitor.py`, `src/powerflow/load.py`, `src/powerflow/meter.py` | node classes | tested by `test_powerflow_load.py` and others |
| `src/powerflow/triplex_node.py`, `src/powerflow/triplex_meter.py`, `src/powerflow/triplex_load.py` | split-phase node classes | tested by `test_powerflow_triplex.py` |
| `src/powerflow/zipload.py`, `src/powerflow/triplex_zipload.py`, `src/powerflow/pqload.py` | weather- and schedule-driven loads | tested by `test_powerflow_zipload.py` |
| `src/powerflow/scheduled_load.py`, `src/powerflow/agricultural.py`, `src/powerflow/industrial.py`, `src/powerflow/public_service.py` | scheduled loads | tested by `test_powerflow_scheduled_load.py` |
| `src/powerflow/building.py` | `Building`: class `building` | 677 lines; tested by `test_powerflow_building.py` |
| `src/powerflow/substation.py`, `src/powerflow/motor.py`, `src/powerflow/vfd.py` | substation, induction motors, drives | tested by `test_powerflow_substation.py`, `test_powerflow_motor.py`, `test_powerflow_vfd.py` |
| `src/powerflow/volt_var_control.py`, `src/powerflow/switch_coordinator.py`, `src/powerflow/load_tracker.py`, `src/powerflow/frequency_gen.py`, `src/powerflow/emissions.py` | controls and system-level objects | tested by the `test_powerflow_<class>.py` of the same name |
| `src/powerflow/voltdump.py`, `src/powerflow/currdump.py`, `src/powerflow/billdump.py`, `src/powerflow/impedance_dump.py` | CSV and XML writers | tested by `test_powerflow_dump.py`, `test_powerflow_impedance_dump.py` |
| `src/powerflow/line_sensor.py`, `src/powerflow/pole.py`, `src/powerflow/pole_mount.py`, `src/powerflow/ductbank.py`, `src/powerflow/fault_check.py` | sensors, poles, duct banks, topology check | tested by the `test_powerflow_<class>.py` of the same name |
| `src/powerflow/powerflow_library.py`, `src/powerflow/line_configuration.py`, `src/powerflow/line_spacing.py`, `src/powerflow/overhead_line_conductor.py`, `src/powerflow/underground_line_conductor.py`, `src/powerflow/triplex_line_configuration.py`, `src/powerflow/triplex_line_conductor.py`, `src/powerflow/transformer_configuration.py`, `src/powerflow/regulator_configuration.py`, `src/powerflow/restoration.py`, `src/powerflow/power_metrics.py`, `src/powerflow/pole_configuration.py` | the library classes | tested by `test_powerflow_library.py` |
| `src/powerflow/data/README.md` | provenance of the data files | |
| `src/powerflow/data/*.csv` | data files gridlabd installs with the module (NAICS, building defaults, loadshapes, occupancy, duct bank configurations, inverter settings) | curated, gridlabd's; package data; `building_loadshapes.csv` 180 kB, don't read, use `head` |

## Tests and validation

| Path | Purpose | Notes |
|---|---|---|
| `src/powerflow/_test/README.md` | how to run the tests, what each checks | |
| `src/powerflow/_test/conftest.py` | empty folder and registries per test, `test_line` stand-in, independent reference solution, helpers | |
| `src/powerflow/_test/test_powerflow_*.py` | tests, one or more per class or topic | fast, no network; `test_powerflow_module.py` also runs the docstring and README doctests |
| `src/powerflow/_test/test_validate_classes.py` | runs the class validation; tests the extractor | |
| `src/powerflow/_test/data/README.md` | test data provenance | |
| `src/powerflow/_test/data/unbalanced_feeder.glm` | feeder written for the tests | |
| `src/powerflow/_test/data/ieee37_open_delta.glm` | IEEE 37-node feeder with an open-delta regulator | curated; used by `test_open_delta_ieee37` in `test_powerflow_transformer.py` |
| `src/powerflow/_validate/README.md` | class validation: inputs, procedure, results (7 differences, #5) | |
| `src/powerflow/_validate/extract_classes.py` | extracts gridlabd's classes from its C++ source | run by hand on a gridlabd checkout |
| `src/powerflow/_validate/validate_classes.py` | compares the registered classes with the extract | run by hand and by `_test/test_validate_classes.py` |
| `src/powerflow/_validate/data/gridlabd_classes.json` | gridlabd 076e78a classes (56 classes, 1382 properties) | generated by `extract_classes.py`; 310 kB, don't read, use `jq` or Python |

## Repository

| Path | Purpose | Notes |
|---|---|---|
| `README.md` | user overview, installation, examples | examples are doctests |
| `CLAUDE.md` | assistant guidance | |
| `DESIGN.md` | package design and decisions | |
| `MANIFEST.md` | this file | |
| `DATAMODEL.json` | data dictionary: globals, classes, published properties, `object` references | generated by `.github/datamodel.py`; 430 kB, don't read, use `jq` |
| `DATAMODEL.md` | Mermaid class diagrams of the data dictionary | generated by `.github/datamodel.py` |
| `CONTRIBUTING.md` | contributor guide | approved-issue rule |
| `TODO.md` | roadmap | |
| `pyproject.toml` | packaging, entry point, package data, pytest and coverage settings | version here |
| `requirements.txt` | dependencies (`arras` and `arras-pypower` from GitHub, numpy, scipy) | |
| `Makefile` | `make docs`, `make test`, `make manifest`, `make datamodel` | |
| `conftest.py` | turns `arras` module installs off in tests | |
| `LICENSE` | MIT | |
| `.gitignore` | | |
| `.gitattributes` | line endings | |
| `.github/workflows/validate.yaml` | CI: manifest, data model, pylint, tests, coverage | also weekly; installs `arras-climate` and `arras-tape` for the tests (`arras-pypower` is a dependency) |
| `.github/workflows/deploy-pages.yml` | docs and coverage report to GitHub Pages | after Validation on `main` |
| `.github/workflows/approved-issue.yaml` | closes new contributors' PRs without an approved issue | `workflow_run` after the trigger below; runs from `main` |
| `.github/workflows/approved-issue-trigger.yaml` | starts the approved-issue check for each opened, reopened, or edited PR | `pull_request`, read-only, runs no PR code |
| `.github/workflows/assign-issues.yaml` | assigns unassigned issues | |
| `.github/check_manifest.py` | checks this file | |
| `.github/datamodel.py` | writes `DATAMODEL.json` and `DATAMODEL.md` from the registered classes; `--check` reports them out of date | run by hand and by CI (`--check`) |

## Don't read

`docs/` (generated), `htmlcov/`, `.venv/`, `*.egg-info/`, `DATAMODEL.json`, `src/powerflow/_validate/data/gridlabd_classes.json` and `src/powerflow/data/building_loadshapes.csv` in full, `src/powerflow/solver.py` and `building.py` in full unless the task is in them.
