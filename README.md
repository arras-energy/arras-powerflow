[![Validation](https://github.com/arras-energy/arras-powerflow/actions/workflows/validate.yaml/badge.svg)](https://github.com/arras-energy/arras-powerflow/actions/workflows/validate.yaml)
[![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Farras-energy.github.io%2Farras-powerflow%2Fcoverage%2Fbadge.json)](https://arras-energy.github.io/arras-powerflow/coverage/)
[![Documentation](https://github.com/arras-energy/arras-powerflow/actions/workflows/deploy-pages.yml/badge.svg)](https://github.com/arras-energy/arras-powerflow/actions/workflows/deploy-pages.yml)

# arras-powerflow

The gridlabd `powerflow` module for [Arras Energy](https://www.arras.energy/), implemented in Python for the [`arras`](https://github.com/arras-energy/arras) engine. Its objects describe a distribution network of nodes and links, and during an `arras` simulation users solve the unbalanced three-phase power flow of that network at each time step. The package registers all 56 classes of gridlabd's `module/powerflow` and the `powerflow::` globals: the base classes `powerflow_object`, `node`, and `link`; `fuse`, `line`, and the `overhead_line`, `underground_line`, and `triplex_line` subclasses (matrices from conductors and spacing by Carson's equations); `transformer` and `regulator` (with automatic tap control); `switch` with `recloser` and `sectionalizer`; `capacitor`, `load`, and `meter`; the triplex classes (`triplex_node`, `triplex_meter`, `triplex_load`, with triplex lines and center-tapped transformers solved on split-phase buses); the weather-driven loads `zipload`, `triplex_zipload`, and `pqload`; the scheduled loads `agricultural`, `industrial`, and `public_service`, and `building`; `substation`, `motor`, `vfd`, `series_reactor`, `volt_var_control`, `frequency_gen`, `emissions`, `switch_coordinator`, `load_tracker`, `pole`, `pole_mount`, `line_sensor`, `ductbank`, and `fault_check`; the `voltdump`, `currdump`, `billdump`, and `impedance_dump` writers; and the library classes (line, transformer, and regulator configurations, spacings, conductors, pole configurations, and the settings of `restoration` and `power_metrics`).

gridlabd's Newton-Raphson solver is replaced by [`pypower8`](https://github.com/eudoxys/pypower8) (MATPOWER 8.1 with the PYPOWER 5.1.16 API), given the network in phase coordinates (one bus per node phase, the full 3x3 link admittances), so unbalanced flows are solved without a sequence reduction. `solver_method` is `NR` (the default), `FD_XB`, `FD_BX`, or `DC`; `FBS` is deprecated and solved with NR. Reliability (faults, reclosing, the `restoration` algorithm), deltamode, and a few other features are not implemented; their globals and properties are published so that models that set them load.

## Documentation

See https://arras-energy.github.io/arras-powerflow for the classes, their properties and behavior, the solver, and the differences from gridlabd.

See https://arras-energy.github.io/arras for the `arras` engine, and https://docs.gridlabd.us/ for HiPAS GridLAB-D.

## Installation

`arras` installs this package itself the first time a model loads the module (`module powerflow;`) and no installed package provides it: it finds this repository, `arras-energy/arras-powerflow`, and installs it with `pip` into the running Python (see `arras.model.install_module()`). To install it ahead of time, for example on a computer without network access at run time:

```bash
pip install "arras-powerflow @ git+https://github.com/arras-energy/arras-powerflow"
```

The package needs Python 3.12, `arras`, which `pip` installs from `arras-energy/arras` when it is not installed already (an installed `arras` is kept), `pypower8`, the solver, which `pip` installs from `eudoxys/pypower8`, and numpy and scipy. Some classes use other modules, which `arras` installs in the same way when a model loads them: a `substation` can follow a `load` of the `pypower` module (distribution `arras-pypower`), and the weather-driven loads, `building`, and `pole` read the weather from objects such as those of the `climate` module (distribution `arras-climate`). The `generators`, `residential`, and `commercial` modules (distributions `arras-generators`, `arras-residential`, and `arras-commercial`) connect their objects to `powerflow` meters and nodes.

## Example

A model loads the module as gridlabd does, with `module powerflow;`. An unbalanced load on a three-phase node, fed through a link from a swing node:

```python
>>> from arras import Model, Runner
>>> m = Model()
>>> m.read_glm("""
... clock { starttime "2020-01-01 00:00:00 UTC"; stoptime "2020-01-01 00:00:00 UTC"; }
... module powerflow { solver_method NR; }
... object node { name n1; phases ABCN; nominal_voltage 2401.8; bustype SWING; }
... object link { name l1; from n1; to n2; phases ABCN; }
... object node { name n2; phases ABCN; nominal_voltage 2401.8; power_A 100000+50000j; power_B 50000; }
... """)
>>> Runner(model=m).returncode
0
>>> m.get_property("l1", "flow_direction")
'CN|BF|AF'
```

Node loads (`power_X`, `current_X`, `shunt_X`, wye or delta, or the `constant_*` and ZIP loads of a `load`) are positive when they draw power. A link of the base class is a small resistance (`powerflow::default_resistance`) on each phase; a `line` takes its impedance from its configuration and length, and its shunt capacitance too when `powerflow::line_capacitance` is true. A `fuse` blows a phase whose current exceeds its `current_limit` and is replaced after its `mean_replacement_time`.

The classes are registered in gridlabd's order:

```python
>>> import powerflow
>>> len(powerflow.classes())
56
>>> [oclass.name for oclass in powerflow.classes()][:8]
['powerflow_object', 'powerflow_library', 'node', 'link', 'capacitor', 'fuse', 'meter', 'line']
```

## Maintenance

```bash
python3.12 -m venv .venv && . .venv/bin/activate
pip install -e . pytest pytest-cov
pip install --no-deps "arras-climate @ git+https://github.com/arras-energy/arras-climate" \
    "arras-pypower @ git+https://github.com/arras-energy/arras-pypower" \
    "arras-tape @ git+https://github.com/arras-energy/arras-tape"  # modules the tests load
pytest --cov                                          # tests, with coverage
python3 src/powerflow/_validate/validate_classes.py    # classes against gridlabd's
python3 .github/check_manifest.py                     # MANIFEST.md covers every file
python3 .github/datamodel.py                          # DATAMODEL.json and DATAMODEL.md from the classes
make docs                                             # documentation in docs/
```

The tests load the `climate`, `pypower`, and `tape` modules, so `arras-climate`, `arras-pypower`, and `arras-tape` are installed for them; `--no-deps` keeps the installed `arras`. The tests install nothing themselves (`conftest.py` turns module installs off). To test with an `arras` working copy rather than its `main`, install it first (`pip install -e ../arras`), then this package with `pip install --no-deps -e .`. See `src/powerflow/_test/README.md` for what the tests check and `src/powerflow/_validate/README.md` for the validation. The coverage report for `main` is published at https://arras-energy.github.io/arras-powerflow/coverage/.

Contributors: see [CONTRIBUTING.md](CONTRIBUTING.md). The design and its decisions are in [DESIGN.md](DESIGN.md), a map of the files in [MANIFEST.md](MANIFEST.md), and the data dictionary of the classes in [DATAMODEL.json](DATAMODEL.json), with its Mermaid diagrams in [DATAMODEL.md](DATAMODEL.md).

## Source Code Repositories

See https://github.com/arras-energy for the project's repositories.
