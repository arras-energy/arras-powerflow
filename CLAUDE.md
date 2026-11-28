# CLAUDE.md

Guidance for Claude when working in the `arras-energy/arras-powerflow`
repository. General package conventions are in the `eudoxys-package` skill
([eudoxys/claude](https://github.com/eudoxys/claude)) and in `arras`'s
`DESIGN.md`; this file records only what is specific to this package.

## What this is

The gridlabd `powerflow` module for the `arras` engine, as its own
distribution (`arras-powerflow`, top-level package `powerflow`,
`arras.modules` entry point `powerflow`). Python 3.12 only, alpha. Input:
models that load `module powerflow;`, with distribution networks of nodes
and links and the controls, loads, and writers on them; output: node
voltages, link flows, and the other objects' property values at each time
step of an `arras.runner.Runner` simulation, files written by the dump
classes, and error and warning lines. `arras` installs this package on
demand when a model loads the module (`arras` decision 6.17).

- Docs site: https://arras-energy.github.io/arras-powerflow (pdoc from docstrings)
- Maintainer: David P. Chassin
- No CLI; the `arras` command runs models that use the module.

## Where things are

- `MANIFEST.md`: map of every file, a task index, and what not to read.
  Read it first instead of listing folders.
- `DESIGN.md`: numbered decisions. Group 12 keeps its `arras` numbers
  (12.1 to 12.35), so "decision 12.3" in code means the same here, in
  `arras`, and in the other module repositories. Group 1 is this
  distribution. Follow the decisions; ask before departing from one.
- `src/powerflow/README.md`: the class hierarchy diagram and class table.

Depends on `arras` (`arras-energy/arras`): the public modules
`arras.exceptions`, `exitcodes`, `globals`, `model`, `module`, `oclass`,
`runner`, and three private modules `arras` keeps for the module packages:
`arras._core` (local time), `arras._values` (property value helpers), and
`arras._pypower` (the vendored PYPOWER 5.1.16 the solver calls). numpy and
scipy directly.

## Core conventions

- One module per class (`node.py` for class `node`), each with one public
  class derived from `_base.PowerflowClass` whose `NAME` is the gridlabd
  class name; `PROPERTIES` lists the published properties in gridlabd's
  publication order. A class is added to `CLASSES` in `__init__.py` in
  gridlabd's registration order (`init.cpp`), to `MODULES` and the class
  list in `_test/test_powerflow_module.py`, and to `ORDER` in
  `_validate/extract_classes.py` (its source file).
- Behavior classes derive from `Node`, `Link`, or `Line` and are listed in
  `_common.BEHAVIORS` (12.2); a link gives its admittance through
  `series_impedance()`/`shunt_admittance()` or `admittance()` with
  `admittance_key()`; nodes give `load_terms()`; both have the solution
  hooks `before_solve()`, `after_solve()`, `next_event()`.
- The network is solved in the module's `sync` solver (`_module.py`),
  after the objects' syncs, by PYPOWER on a three-phase admittance matrix
  in phase coordinates (`solver.py`, 12.3); don't add sequence reductions.
- Per-object state is kept per model and object name
  (`_common.object_state()`), not in the model.
- Messages reproduce gridlabd's text; a change in a message or result is a
  difference from gridlabd: list it in the module docstring's numbered
  "Differences from gridlabd" and in the decision of its class
  (`arras` decision 1.4).
- Property values are read and written with `arras._values`
  (`get_double()`, `set_complex()`, ...); don't copy them here.
- Errors raise `PowerflowError` (an `arras.exceptions.ArrasException`).

## Build, test, docs

```bash
python3.12 -m venv .venv && . .venv/bin/activate
pip install --upgrade pip && pip install -e . pytest pytest-cov
pip install --no-deps "arras-climate @ git+https://github.com/arras-energy/arras-climate" \
    "arras-pypower @ git+https://github.com/arras-energy/arras-pypower" \
    "arras-tape @ git+https://github.com/arras-energy/arras-tape"
pytest --cov
python3 src/powerflow/_validate/validate_classes.py
python3 .github/check_manifest.py
make docs
```

`pip install -e .` installs `arras` from its `main` unless one is
installed, and replaces an editable `arras` with `main` when it resolves
the requirement anew; to test against an `arras` working copy, install it
first (`pip install -e ../arras`) and then this package with
`pip install --no-deps -e .`. Tests take about 15 seconds, need no
network, and turn `arras` module installs off (`conftest.py`). CI
installs non-editable and also runs weekly, because `arras` `main`
changes without a push here.

## Known rough edges (don't "fix" silently; mention or ask)

- The package imports the private `arras._core`, `arras._values`, and
  `arras._pypower` (`DESIGN.md`, Known issues).
- The class validation finds 16 differences from gridlabd's class
  definitions: the `load` power factor defaults (#4, which changes
  results) and four other classes (#5). They are `EXPECTED` in
  `_test/test_validate_classes.py`; fix them through those issues.
- Child and swing meters measure the wrong current (#1, #3), and the IEEE
  13 feeder of `test_fqm_constant_pq` does not converge (#2);
  `arras-generators` and `arras-commercial` work around them in their
  autotests, so a fix may change their results.
- gridlabd's powerflow autotests are not ported; the tests use a stand-in
  line class (`test_line`) and independent solutions (12.10).
- Kept gridlabd quirks are listed in the decisions (12.7 to 12.35, "Kept"):
  e.g. the duct bank's dimensionally odd formula (12.34) and
  `triplex_zipload`'s schedule division (12.20).
- `generators`, `commercial`, and `residential` (their own distributions)
  read and write powerflow properties (meter accumulators,
  `residential_nominal_current_X`) and call `_common.isa()`; changing
  those breaks them (decision 1.2).

## Working rules

- Don't commit generated output (`docs/`, `htmlcov/`, `.coverage`, files
  the tests write).
- `src/powerflow/data/` holds the data files gridlabd installs with the
  module (package data, `pyproject.toml`); `src/powerflow/_test/data/` is
  curated test input with its README.
- When a class, property, message, or result changes: update the module
  docstring and its example output, the package docstring, the README,
  `DESIGN.md`, and, for class definitions, re-run the class validation and
  update `EXPECTED` in `_test/test_validate_classes.py` and
  `_validate/README.md`.
- Update `MANIFEST.md` when adding, moving, or deleting files.
- A change that needs a change in `arras` (the value helpers, `_core`,
  the vendored PYPOWER, the runner) goes to `arras` first; this
  repository's CI uses `arras` `main`.
